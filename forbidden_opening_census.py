"""Exhaustive physical one-seat opening action support under actual FIVE/SIX shields.

Enumerate all legal unordered 5/6-card multisets, weighted by physical
three-copy labeled-card multiplicity. This is an outside design-time
proof/census, not a post-deal player observation.

Research question: Can an attributed action be naturally IMPOSSIBLE for
one fixed seat, so its deliberate use forms a zero-false-positive signal
without costly noncodeword erasure sentinels?
"""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb
from random import Random
import argparse

from policy_conditioned_posterior import actual_shield


def physical_weight(hand):
    counts=Counter(hand)
    if counts and max(counts.values())>3:
        return 0
    weight=1
    for k in counts.values():
        weight*=comb(3,k)
    return weight


def census(players):
    if players not in (5,6):
        raise ValueError("only FIVE/SIX one-card STANDARD")
    h=30//players
    ref=actual_shield(players)
    totals=[Counter() for _ in range(players)]
    witness={}
    counts=0
    total=0
    for hand in combinations_with_replacement(range(1,11),h):
        ways=physical_weight(hand)
        if ways==0:
            continue
        counts+=1
        total+=ways
        for seat in range(players):
            action=ref(hand,1,(),seat,Random(0))
            assert action in hand
            data=totals[seat]
            data["total"]+=ways
            data[f"natural_{action}"]+=ways
            for value in set(hand):
                data[f"held_{value}"]+=ways
                if value!=1 and action==1 and hand.count(1)==1:
                    data[f"trigger_{value}"]+=ways
                    witness.setdefault((seat,value,"trigger"),hand)
            witness.setdefault((seat,action,"natural"),hand)
    assert total==comb(30,h), (players,total,comb(30,h))
    assert all(s["total"]==total for s in totals)
    rows=[]
    for seat,stat in enumerate(totals):
        for value in range(2,11):
            natural=stat[f"natural_{value}"]
            held=stat[f"held_{value}"]
            trigger=stat[f"trigger_{value}"]
            if not held:
                raise AssertionError("every physical number must be sometimes held")
            rows.append((seat,value,natural,trigger,held))
    ranked=sorted((r for r in rows if r[2]==0),key=lambda r:(-r[3],r[0],-r[1]))
    print("FORBIDDEN_OPENING_CENSUS",players,
          "physical_hands",total,"legal_multisets",counts,
          "forbidden",len(ranked),"top_fifteen",
          ranked[:15],flush=True)
    print("FORBIDDEN_OPENING_SEAT_AUDIT",players,
          {p:{v:totals[p][f"natural_{v}"] for v in range(1,11)}
           for p in range(players)},flush=True)
    print("FORBIDDEN_OPENING_FIRST_TRIGGER_WITNESSES",players,
          {(seat,v):witness.get((seat,v,"trigger"))
           for seat,v,normal,trigger,held in ranked[:8]},flush=True)
    return totals,ranked


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    args=p.parse_args()
    census(args.players)
