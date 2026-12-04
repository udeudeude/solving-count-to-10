"""Audit why first-round yield-ten reverses sign in 4/5/6 STANDARD.

This is an OFFLINE diagnostic: it reconstructs all opponent first-round
actions using actual dealt hands, solely to measure the unobserved
number K of OTHER target-1 attempts. The PLAYING policy itself does not
access these opponent hands. Predeal seat roles and original one-card
policies remain unchanged. No Bayesian posterior is reused.
"""
from collections import Counter
from math import sqrt
from random import Random

from game import deal, play
from target_yield_six import control, SacrificeTen
from final_round_reservation import independent_replay


def first_actions(base, hands):
    return tuple(base(tuple(hand), 1, (), p, Random(0))
                 for p,hand in enumerate(hands))


def analyze(players, start, count, audit=30):
    if players not in (4,5,6) or count < 2:
        raise ValueError("only 4/5/6 STANDARD with at least two deals")
    base = control(players)
    yield_policy = SacrificeTen(players)
    tally = Counter()
    witnesses = {}
    for i in range(count):
        seed=start+i
        hands=deal(players, Random(seed))
        original=first_actions(base,hands)
        first = tuple(yield_policy(tuple(hand), 1, (), p, Random(0))
                      for p,hand in enumerate(hands))
        assert all(first[p]==original[p] for p in range(1,players))
        changed=(first[0]!=original[0])
        if changed:
            tally["qualified"]+=1
            assert original[0]==1 and first[0]==10
            assert hands[0].count(1)==1 and 10 in hands[0]
            others=sum(v==1 for v in original[1:])
            tally[f"K{others}"]+=1
            assert Counter(original)[1]==others+1
            assert Counter(first)[1]==others
            assert (Counter(original)[1]==1)==(others==0)
            assert (Counter(first)[1]==1)==(others==1)
            witnesses.setdefault(f"K{others}", seed)
            if others==0:
                tally["first_target_harmed"]+=1
            elif others==1:
                tally["first_target_helped"]+=1
            else:
                tally["first_target_neutral"]+=1
        elif first!=original:
            raise AssertionError("non-specialist changed first-round action")
        if i<audit:
            # Recheck actual one-card engine and honest attributable histories.
            a, ha = play(hands, base, trace=True, cards_per_turn=1)
            b, hb = play(hands, yield_policy, trace=True, cards_per_turn=1)
            assert (independent_replay(hands,ha)>10)==a
            assert (independent_replay(hands,hb)>10)==b
            assert tuple(v for _,v in ha[0][1])==original
            assert tuple(v for _,v in hb[0][1])==first
            if players==4:
                assert [len(h) for h in hands]==[8,8,7,7]
    m=tally["qualified"]
    if m:
        help_count=tally["first_target_helped"]
        harmed=tally["first_target_harmed"]
        gain=(help_count-harmed)/m
        var=((help_count+harmed)/m-gain*gain)*m/(m-1) if m>1 else 0
        half=100*1.96*sqrt(max(var,0)/m)
        rate=100*gain
        baseline_unique=100*harmed/m
        changed_unique=100*help_count/m
    else:
        rate=half=baseline_unique=changed_unique=0
    print("YIELD_MECHANISM", players,start,count,"qualified",m,
          "K_distribution",{k:v for k,v in sorted(tally.items())
                            if k.startswith("K")},
          "baseline_unique_1_percent",round(baseline_unique,5),
          "yield_unique_1_percent",round(changed_unique,5),
          "conditional_gain_pp",round(rate,5),
          "conditional_95_half_pp",round(half,5),
          "witnesses",witnesses,flush=True)
    return tally


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int)
    a=ap.parse_args()
    analyze(a.players,a.start,a.count)
