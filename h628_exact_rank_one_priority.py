"""H628 exact decentralized rank-one first-row protocol, original 30-card 4/5/6 STANDARD.
Optimize first-round rank-1 uniqueness only, NOT complete-game victory.
Private input: own number of rank-1 copies, own seat. No opponent hand.
"""
from collections import Counter
from itertools import combinations
from math import comb,prod
from random import Random
import argparse,json

CAP={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
START={4:(20634040000,20634140000),5:(20634050000,20634150000),
       6:(20634060000,20634160000)}
DEN=comb(30,3)
def comps(n,k):
    if n==1:
        yield (k,)
    else:
        for a in range(k+1):
            for t in comps(n-1,k-a):yield (a,)+t
def occupancies(n):
    assert n in CAP
    a=[(c,prod(comb(h,k) for h,k in zip(CAP[n],c))) for c in comps(n,3)]
    assert sum(w for _,w in a)==DEN
    return a
def emit(count,seat,singles,doubles):
    if count==0:return False
    if count==1:return bool(singles&(1<<seat))
    if count==2:return bool(doubles&(1<<seat))
    assert count==3
    return True # All three rank-1 cards at this seat: no collision possible.
def score(n,singles,doubles):
    if n not in CAP or min(singles,doubles)<0 or (singles|doubles)>>n:
        raise ValueError("invalid seat masks")
    return sum(w for c,w in occupancies(n) if
               sum(emit(v,i,singles,doubles) for i,v in enumerate(c))==1)
def maximize(n):
    best=-1;winners=[]
    for s in range(1<<n):
        for d in range(1<<n):
            v=score(n,s,d)
            if v>best:best=v;winners=[(s,d)]
            elif v==best:winners.append((s,d))
    return best,winners
def slot_score(n,singles,doubles):
    """Independent all-4060-physical-triples auditor (no weighted counts)."""
    slots=tuple(i for i,h in enumerate(CAP[n]) for _ in range(h))
    assert len(slots)==30
    wins=0
    for triple in combinations(range(30),3):
        counts=Counter(slots[j] for j in triple)
        wins+=sum(emit(counts[i],i,singles,doubles) for i in range(n))==1
    return wins
def exact(n):
    best,winners=maximize(n)
    full=(1<<n)-1
    seat=max(range(n),key=lambda i:CAP[n][i])
    canonical=(1<<seat,full)
    assert canonical in winners
    baseline=score(n,full,full)
    single=score(n,1<<seat,1<<seat)
    assert slot_score(n,*canonical)==best
    assert slot_score(n,full,full)==baseline
    assert slot_score(n,1<<seat,1<<seat)==single
    return dict(players=n,sizes=CAP[n],denominator=DEN,
                exact_best=best,probability=best/DEN,
                number_of_maximizers=len(winners),
                designated_singleton_seat=seat,
                all_double_holders_may_send=True,
                all_holders_send=baseline,sole_designee_send=single,
                independent_4060_physical_triples_verified=True)
def first_row(hands,singles,doubles):
    row=[]
    for i,hand in enumerate(hands):
        if emit(hand.count(1),i,singles,doubles):row.append(1)
        else:row.append(min(v for v in hand if v!=1))
        assert row[-1] in hand
    return row
def block(n,start,games=10000):
    from game import deal
    from standard_champions import champion_standard
    if n not in CAP or start not in START[n] or not 2<=games<=10000:
        raise ValueError("registered original development only")
    full=(1<<n)-1; designated=1<<max(range(n),key=lambda i:CAP[n][i])
    flags={k:bytearray() for k in ("champion","optimal","all_holders","designated")}
    examples={}
    for j in range(games):
        seed=start+j
        hands=deal(n,Random(seed))
        assert tuple(map(len,hands))==CAP[n]
        assert Counter(v for hand in hands for v in hand)==Counter({v:3 for v in range(1,11)})
        policy=champion_standard(n); rng=Random(seed+10000000)
        champ=[policy(tuple(hand),1,(),i,rng) for i,hand in enumerate(hands)]
        assert all(type(v) is int and v in hand for v,hand in zip(champ,hands))
        rows={"champion":champ,"optimal":first_row(hands,designated,full),
              "all_holders":first_row(hands,full,full),
              "designated":first_row(hands,designated,designated)}
        for key,row in rows.items():flags[key].append(int(row.count(1)==1))
        if rows["optimal"].count(1)==1 and champ.count(1)!=1:
            examples.setdefault("optimal_only",dict(seed=seed,ones=[h.count(1) for h in hands],champion=champ,optimal=rows["optimal"]))
        if champ.count(1)==1 and rows["optimal"].count(1)!=1:
            examples.setdefault("champion_only",dict(seed=seed,ones=[h.count(1) for h in hands],champion=champ,optimal=rows["optimal"]))
        if (j+1)%2000==0:print("H628_PROGRESS",n,start,j+1,flush=True)
    a=flags["optimal"];b=flags["champion"]
    return dict(players=n,start=start,games=games,wins={k:sum(v) for k,v in flags.items()},
                paired_vs_champion=dict(rescues=sum(x and not y for x,y in zip(a,b)),
                                        regressions=sum(y and not x for x,y in zip(a,b))),
                flags_hex={k:bytes(v).hex() for k,v in flags.items()},examples=examples,
                caveat="Rank-1 uniqueness on first row ONLY; not a complete-game result.")
def run(players=(4,5,6),games=10000,output="H628_RUNTIME.json"):
    results=dict(study="H628",exact=[exact(n) for n in players],
                 blocks=[block(n,s,games) for n in players for s in START[n]],
                 pristine_holdouts=True)
    with open(output,"w",encoding="utf-8") as f:json.dump(results,f,sort_keys=True,indent=2)
    for e in results["exact"]:print("H628_EXACT",json.dumps(e,sort_keys=True),flush=True)
    for b in results["blocks"]:
        print("H628_BLOCK",json.dumps({k:v for k,v in b.items() if k!="flags_hex"},sort_keys=True),flush=True)
    print("H628_COMPLETE",output,flush=True)
    return results
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",nargs="+",type=int,choices=(4,5,6),default=(4,5,6))
    p.add_argument("--games",type=int,default=10000)
    p.add_argument("--output",default="H628_RUNTIME.json")
    a=p.parse_args();run(a.players,a.games,a.output)
