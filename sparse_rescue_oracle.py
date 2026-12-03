"""Unplayable sparse-rescue oracle: WHO must change, rather than HOW MANY seats
are publicly nominated, after freezing the STANDARD 4/5/6-player openings.

Hypothesis S28-1 (predeclared): in most opening-fixed salvageable six-player
deals, at most three seat decisions need to change from BookSix. If so,
choosing the right *identities* of helpers could matter more than choosing
better decisions for three fixed public seats.

Unlike seat_control_oracle's fixed public nomination prefix, this
full-information oracle may choose a DIFFERENT subset of k players for every
actual deal. It is strictly an upper bound, never a legal strategy.
"""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from seat_control_oracle import (
    OPENING_ROUNDS, evaluate_deal, opening_policy, remaining_after_opening,
    two_round_win, nomination,
)

SEEDS = {4:(91700000,91800000),
         5:(91900000,92000000),
         6:(92100000,92200000)}


def minimum_edits(hands, policy, prefix, players):
    if len(prefix)!=OPENING_ROUNDS[players]:
        raise ValueError("opening prefix length mismatch")
    target=prefix[-1][2]
    left=remaining_after_opening(hands,prefix,len(prefix))
    base=tuple(policy(hand,target,tuple(prefix),p,Random(0))
               for p,hand in enumerate(left))
    assert all(b in h for b,h in zip(base,left))
    options=[(b,)+tuple(v for v in sorted(set(h)) if v!=b)
             for h,b in zip(left,base)]
    maxchanges=sum(len(x)>1 for x in options)
    # The impossible sentinel must exceed the FULL public-seat capacity,
    # even when duplicate-only hands leave fewer discretionary choices.
    best=len(nomination(players,target))+1
    for chosen in product(*options):
        changes=sum(v!=b for v,b in zip(chosen,base))
        if changes>=best:
            continue
        if two_round_win(target,left,chosen):
            best=changes
            if best==0:
                break
    return best


def cohort(players,start,n=10000,audit=20):
    assert players in SEEDS and n>1
    freq=Counter()
    witnesses={}
    base=opening_policy(players)
    r=OPENING_ROUNDS[players]
    maximum=2 if players==4 else players
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        won,hist=play(hands,base,trace=True,cards_per_turn=1)
        if i<audit:
            assert (independent_replay(hands,hist)>10)==won
        if won and len(hist)<=r:
            m=0
        else:
            assert len(hist)>r
            m=minimum_edits(hands,base,hist[:r],players)
            assert (m==0)==bool(won)
        freq[m]+=1
        witnesses.setdefault(m,seed)
        if i<audit:
            selected=evaluate_deal(players,hands)
            # Full-control feasibility does not depend on how it is partitioned.
            assert (m<=maximum)==(selected<=maximum)
    for k in range(maximum+1):
        count=sum(freq[j] for j in range(k+1))
        p=count/n
        print("SPARSE_RESCUE",players,"start",start,"n",n,
              "at_most_changes",k,"salvageable",count,
              "rate_pct",round(100*p,4),
              "95_half_pp",round(196*sqrt(p*(1-p)/n),4),flush=True)
    print("SPARSE_BINS",players,start,dict(sorted(freq.items())),
          "first_seed_for_each_bin",dict(sorted(witnesses.items())),
          flush=True)
    return freq


if __name__=="__main__":
    import sys
    players=int(sys.argv[1]) if len(sys.argv)>1 else 6
    start=int(sys.argv[2]) if len(sys.argv)>2 else SEEDS[players][0]
    n=int(sys.argv[3]) if len(sys.argv)>3 else 100
    if start not in SEEDS.get(players,()):
        raise SystemExit("unregistered cohort")
    cohort(players,start,n)
