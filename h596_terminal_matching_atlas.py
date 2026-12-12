"""H596: independent final-row exact matching audit of H593 rank-silent losses.

No H589 suffix solver; original champion plays only own hand and public history.
All postgame opponent-card inspection is retrospective. A terminal one-card
win iff every required rank is assigned to a distinct seat owning it and
every unassigned seat can play a rank below the current target.
"""
import json
from collections import Counter
from itertools import permutations,product
from random import Random

from game import deal,play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h591_independent_terminal_bruteforce import remaining,next_count


def matching_winners(hands,target):
    """Exact terminal theorem, independent of brute simultaneous rows."""
    n=len(hands)
    needed=tuple(range(target,11))
    if len(needed)>n: return (),False
    rank_match=False
    winners=[]
    for seats in permutations(range(n),len(needed)):
        if not all(v in hands[s] for v,s in zip(needed,seats)):
            continue
        rank_match=True
        assigned=set(seats)
        row=[None]*n
        for v,s in zip(needed,seats):row[s]=v
        for s in range(n):
            if s not in assigned:
                obsolete=[v for v in hands[s] if v<target]
                if not obsolete:break
                row[s]=min(obsolete)
        else:
            assert next_count(target,row)>10
            winners.append(tuple(row))
    return tuple(sorted(set(winners))),rank_match


def brute_winners(hands,target):
    return tuple(row for row in product(*(sorted(set(h)) for h in hands))
                 if next_count(target,row)>10)


def study():
    with open("H595_CAPTURED_H593_VERIFIED_SOURCE.json") as f:raw=json.load(f)
    out={}
    for n,name in ((4,"four"),(5,"five"),(6,"six")):
        src=raw["source"][name]
        cap={4:7,5:6,6:5}[n]
        cases=[x for x in src["sample_cases"]
               if x["rank_silent"] and x["fatal_round"]==cap-1]
        result=[]
        for case in cases:
            seed=case["seed"]
            physical=deal(n,Random(seed))
            won,hist=play(physical,champion_standard(n),
                           Random(seed+10000000),cards_per_turn=1,trace=True)
            assert not won and (independent_replay(physical,hist)<=10)
            k=case["fatal_round"]
            assert hist[k-1][2]==case["target_after"]
            rem=remaining(physical,hist[:k])
            assert all(rem)
            target=hist[k-1][2]
            matched,rank_match=matching_winners(rem,target)
            brute=brute_winners(rem,target)
            assert matched==brute,(n,seed,target,matched,brute)
            assert not matched,(n,seed,"claimed first fatal with terminal winner")
            mechanism="unavoidable_filler" if rank_match else "rank_assignment"
            result.append(dict(seed=seed,round=k,target=target,mechanism=mechanism,
                rows_possible=1 if n in (5,6) else len(tuple(product(*(sorted(set(h)) for h in rem))))))
        counts=dict(Counter(e["mechanism"] for e in result))
        out[name]=dict(players=n,final_round_silent_cases=len(result),
                       mechanisms=counts,examples=result)
        print("H596_COUNT "+name+" "+json.dumps({k:v for k,v in out[name].items() if k!="examples"},sort_keys=True),flush=True)
    print("H596_RESULT "+json.dumps(out,sort_keys=True),flush=True)


if __name__=="__main__":
    study()
