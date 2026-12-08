"""H280: integer-linear EXACT physical winning-schedule feasibility, not live policy.

Necessary and sufficient binary formulation for an omniscient full original
deal schedule to count to ten. Every positive witness is independently
replayed, no original player's cards move between hands.
SciPy/HiGHS solver-reported infeasibility needs independent crosscheck.
"""
from collections import Counter
from random import Random
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
import argparse
import json
import numpy as np

from game import deal, play
from final_round_reservation import independent_replay
from h279_omniscient_feasibility import RetrospectiveSchedule

COUNTS=(4,5,6)
STARTS={4:(1991400000,1992400000),
        5:(1991500000,1992500000),
        6:(1991600000,1992600000)}
ADVERSARIAL={4:2000400000,5:2000500000,6:2000600000}
SAMPLE=100
CHALLENGES=120


def check_original(hands):
    players=len(hands)
    sizes=(8,8,7,7) if players==4 else (30//players,)*players
    if players not in COUNTS or tuple(map(len,hands))!=sizes:
        raise ValueError("invalid original 4/5/6 hand capacities")
    if Counter(v for h in hands for v in h)!=Counter({v:3 for v in range(1,11)}):
        raise ValueError("original 30 physical cards required")


def adversarial_hands(players,case):
    """Publicly predetermined stress inputs, NOT uniform deal samples."""
    if players not in COUNTS or not 0<=case<CHALLENGES:
        raise ValueError("invalid frozen adversarial test")
    rng=Random(ADVERSARIAL[players]+case)
    sizes=(8,8,7,7) if players==4 else (30//players,)*players
    ranks=list(range(1,11))
    rng.shuffle(ranks)
    if case<60:
        deck=[v for rank in ranks for v in (rank,rank,rank)]
        shift=case%30
        deck=deck[shift:]+deck[:shift]
        out=[]
        for size in sizes:
            out.append(deck[:size])
            deck=deck[size:]
        check_original(out)
        return out
    hands=[[] for _ in sizes]
    for rank in ranks:
        for copy in range(3):
            choices=[seat for seat in range(players)
                     if len(hands[seat])<sizes[seat]]
            # Deliberately cluster three copies at one seat when capacity
            # allows; random secondary ties produce diverse physical hands.
            seat=max(choices,key=lambda s:(100*hands[s].count(rank),
                                           rng.random()))
            hands[seat].append(rank)
    check_original(hands)
    return hands


def exact_schedule(hands,seconds=10):
    """MIP integer feasibility for a centralized hindsight schedule.

    Status 0 returns full physical witness, 2 is solver-reported infeasible,
    1 is time limit; other codes must not silently be called impossible.
    """
    check_original(hands)
    players=len(hands)
    T=max(map(len,hands))
    cards=[(seat,v) for seat,hand in enumerate(hands) for v in hand]
    n=len(cards)
    xcount=n*T
    variables=xcount+10*T
    rows=[]
    lows=[]
    highs=[]
    def x(card,t):return card*T+t
    def w(rank,t):return xcount+(rank-1)*T+t
    def add(row,lo,hi):
        rows.append(row)
        lows.append(lo)
        highs.append(hi)
    for card in range(n):
        add({x(card,t):1 for t in range(T)},1,1)
    for seat,hand in enumerate(hands):
        held=[c for c,(s,_v) in enumerate(cards) if s==seat]
        for t in range(T):
            active=int(t<len(hand))
            add({x(c,t):1 for c in held},active,active)
    for rank in range(1,11):
        relevant=[c for c,(_seat,v) in enumerate(cards) if v==rank]
        add({w(rank,t):1 for t in range(T)},1,1)
        for t in range(T):
            lower={x(c,t):1 for c in relevant}
            lower[w(rank,t)]=-1
            add(lower,0,np.inf)
            upper={x(c,t):1 for c in relevant}
            upper[w(rank,t)]=2
            add(upper,-np.inf,3)
    for rank in range(1,10):
        for t in range(T):
            cumulative={w(rank,s):1 for s in range(t+1)}
            cumulative.update({w(rank+1,s):-1 for s in range(t+1)})
            add(cumulative,0,np.inf)
    matrix=lil_matrix((len(rows),variables),dtype=np.float64)
    for i,row in enumerate(rows):
        for j,coefficient in row.items():
            matrix[i,j]=coefficient
    answer=milp(
        np.zeros(variables),
        integrality=np.ones(variables),
        bounds=Bounds(np.zeros(variables),np.ones(variables)),
        constraints=LinearConstraint(matrix.tocsr(),lows,highs),
        options={"time_limit":float(seconds),"mip_rel_gap":0.0})
    if answer.status!=0:
        return {"status":int(answer.status),"witness":None,
                "message":str(answer.message)}
    result=[[-1]*len(hand) for hand in hands]
    for card,(seat,value) in enumerate(cards):
        selected=[t for t in range(T) if answer.x[x(card,t)]>0.5]
        if len(selected)!=1 or selected[0]>=len(hands[seat]):
            raise AssertionError("solver returned fractional/illegal card round")
        t=selected[0]
        if result[seat][t]!=-1:
            raise AssertionError("two physical cards from one seat same round")
        result[seat][t]=value
    orders=tuple(tuple(row) for row in result)
    for hand,order in zip(hands,orders):
        if Counter(hand)!=Counter(order):
            raise AssertionError("solver changed ownership or multiset")
    won,trace=play(hands,RetrospectiveSchedule(orders),Random(0),
                   cards_per_turn=1,trace=True)
    if not won or independent_replay(hands,trace)<=10:
        raise AssertionError("MILP feasible schedule does NOT really win")
    return {"status":0,"witness":orders,"message":str(answer.message),
            "winning_rounds":len(trace)}


def cohort(mode,players,start,n):
    if mode not in ("original","adversarial") or players not in COUNTS:
        raise ValueError("primary counts only")
    if mode=="original" and (start not in STARTS[players] or not 1<=n<=SAMPLE):
        raise ValueError("unfrozen original source seeds")
    if mode=="adversarial" and (start!=ADVERSARIAL[players] or not 1<=n<=CHALLENGES):
        raise ValueError("unfrozen adversarial physical cases")
    counts=Counter()
    witnesses=[]
    counterexamples=[]
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed)) if mode=="original" else adversarial_hands(players,i)
        check_original(hands)
        result=exact_schedule(hands)
        counts["games"]+=1
        if result["status"]==0:
            counts["certified_winnable"]+=1
            if len(witnesses)<3:
                witnesses.append({"seed_or_case":seed,
                                  "original_hands":hands,
                                  "winning_own_seat_orders":result["witness"],
                                  "winning_rounds":result["winning_rounds"]})
        else:
            counts["status_"+str(result["status"])]+=1
            counterexamples.append({"seed_or_case":seed,
                                    "hands":hands,
                                    "solver_message":result["message"],
                                    "status":result["status"]})
        if (i+1)%25==0:
            print("H280_PROGRESS",mode,players,start,i+1,dict(counts),flush=True)
    output={"mode":mode,"players":players,"start":start,
            "games":n,"counts":dict(counts),
            "feasible_witness_examples":witnesses,
            "solver_unconfirmed_or_infeasible_examples":counterexamples}
    print("H280_COMPLETE",json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("original","adversarial"))
    p.add_argument("players",type=int,choices=COUNTS)
    p.add_argument("start",type=int)
    p.add_argument("n",type=int)
    args=p.parse_args()
    cohort(args.mode,args.players,args.start,args.n)
