"""H281 retrospective fixed consecutive-rank-pair timetable, exploratory only.

Demand exactly one of ranks 1 and 2 in round 1, 3 and 4 in round 2,
... 9 and 10 in round 5. This stronger requirement than an ordinary
winning schedule is NOT a legal decentralized no-communication policy.
All solver-feasible certificates are replayed independently with game.py.
"""
from collections import Counter
from random import Random
import argparse
import json
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
from game import deal
from h280_exact_omni_milp import check_original
from h279_omniscient_feasibility import validate_certificate

BASE=3232810000
STRESS=3281200000


def solve_fixed_pair(hands,seconds=10):
    check_original(hands)
    sizes=tuple(map(len,hands))
    T=max(sizes)
    cards=[(seat,v) for seat,h in enumerate(hands) for v in h]
    n=len(cards)
    rows=[]
    lo=[]
    hi=[]
    def x(i,t):return i*T+t
    def add(row,a,b):
        rows.append(row)
        lo.append(a)
        hi.append(b)
    for i in range(n):
        add({x(i,t):1 for t in range(T)},1,1)
    for seat,size in enumerate(sizes):
        held=[i for i,(s,v) in enumerate(cards) if s==seat]
        for t in range(T):
            active=int(t<size)
            add({x(i,t):1 for i in held},active,active)
    for v in range(1,11):
        t=(v-1)//2
        add({x(i,t):1 for i,(_seat,rank) in enumerate(cards) if rank==v},1,1)
    A=lil_matrix((len(rows),n*T),dtype=np.float64)
    for i,row in enumerate(rows):
        for j,value in row.items():A[i,j]=value
    out=milp(np.zeros(n*T),
             integrality=np.ones(n*T),
             bounds=Bounds(np.zeros(n*T),np.ones(n*T)),
             constraints=LinearConstraint(A.tocsr(),lo,hi),
             options={"time_limit":float(seconds),"mip_rel_gap":0.0})
    if out.status!=0:
        return int(out.status),None,str(out.message)
    orders=[[-1]*size for size in sizes]
    for i,(seat,v) in enumerate(cards):
        chosen=[t for t in range(T) if out.x[x(i,t)]>.5]
        if len(chosen)!=1 or chosen[0]>=sizes[seat]:
            raise AssertionError("nonintegral or illegal physical card assignment")
        t=chosen[0]
        if orders[seat][t]!=-1:
            raise AssertionError("two cards at one seat and round")
        orders[seat][t]=v
    certificate=tuple(tuple(row) for row in orders)
    won,trace=validate_certificate(hands,certificate)
    if not won:
        raise AssertionError("solver returned nonwinning physical schedule")
    for t in range(5):
        counts=Counter(hand[t] for hand in certificate if t<len(hand))
        if counts[2*t+1]!=1 or counts[2*t+2]!=1:
            raise AssertionError("incorrect consecutive rank pair uniqueness")
    return 0,certificate,str(out.message)


def scenario(players,mode,k):
    if players not in (4,5,6) or k<0:
        raise ValueError("primary STANDARD players, nonnegative sample")
    if mode in ("uniform","grouped"):
        rng=Random(BASE+players*2000+k)
        if mode=="uniform":
            return deal(players,rng)
        ranks=list(range(1,11))
        rng.shuffle(ranks)
        deck=[v for rank in ranks for v in (rank,rank,rank)]
        shift=rng.randrange(30)
        deck=deck[shift:]+deck[:shift]
        sizes=(8,8,7,7) if players==4 else (30//players,)*players
        hands=[]
        for size in sizes:
            hands.append(deck[:size])
            deck=deck[size:]
        return hands
    if mode=="stress":
        if players!=6:
            raise ValueError("stress trials only registered for SIX")
        rng=Random(STRESS+k)
        deck=[v for v in range(1,11) for _ in range(3)]
        variety=k%3
        if variety==0:
            rng.shuffle(deck)
        elif variety==1:
            rng.shuffle(deck)
            deck.sort(key=lambda v:v+rng.uniform(-3,3))
        else:
            ranks=list(range(1,11))
            rng.shuffle(ranks)
            deck=[v for rank in ranks for v in (rank,rank,rank)]
            shift=rng.randrange(30)
            deck=deck[shift:]+deck[:shift]
        return [deck[i::6] for i in range(6)] if variety!=2 else [
            deck[5*i:5*(i+1)] for i in range(6)]
    raise ValueError("mode is uniform, grouped, or stress")


def exploratory_cohort(players,mode,n):
    bound=3000 if mode=="stress" else 600
    if not 1<=n<=bound:
        raise ValueError("only frozen exploratory sizes")
    counts=Counter()
    first_failed=None
    first_witness=None
    for k in range(n):
        hands=scenario(players,mode,k)
        status,orders,message=solve_fixed_pair(hands)
        counts[str(status)]+=1
        if status==0 and first_witness is None:
            first_witness={"case":k,"hands":hands,"orders":orders}
        elif status!=0 and first_failed is None:
            first_failed={"case":k,"hands":hands,"status":status,
                          "message":message}
    output={"players":players,"mode":mode,"games":n,
            "solver_status_counts":dict(sorted(counts.items())),
            "first_constructive_witness":first_witness,
            "first_fixed_timetable_failure":first_failed,
            "classification":"EXPLORATORY retrospective physical schedule, not live strategy"}
    print("H281_EXPLORATORY",json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("mode",choices=("uniform","grouped","stress"))
    p.add_argument("n",type=int)
    a=p.parse_args()
    exploratory_cohort(a.players,a.mode,a.n)
