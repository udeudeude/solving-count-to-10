"""Frozen paired, independently replayed STANDARD six-player opening holdouts.

NO learned model or Bayesian posterior is used. This is solely an empirical
comparison of two simple, lawful public ownership books with equal one-card
rules. Never tune the table against these reserved cohorts.
"""
from math import sqrt
from random import Random
import sys

from evolved_codebook import BOOK, BookSix
from final_round_reservation import independent_replay
from game import deal, play
from rebalanced_six import REBALANCED_BOOK, RebalancedSix


def confirmation(start, n, audit=40):
    assert start in (98500000, 98600000)
    assert n > 1
    assert REBALANCED_BOOK[3:] == BOOK[3:]
    original, candidate = BookSix(), RebalancedSix()
    controls=challengers=rescues=regressions=0
    rescue_seed=regression_seed=None
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        if i<audit:
            o,oh=play(hands,original,cards_per_turn=1,trace=True)
            c,ch=play(hands,candidate,cards_per_turn=1,trace=True)
            assert (independent_replay(hands,oh)>10)==o
            assert (independent_replay(hands,ch)>10)==c
            assert all(len(plays)==6 for _,plays,_ in oh)
            assert all(len(plays)==6 for _,plays,_ in ch)
        else:
            o=play(hands,original,cards_per_turn=1)
            c=play(hands,candidate,cards_per_turn=1)
        controls+=int(o)
        challengers+=int(c)
        if c and not o:
            rescues+=1
            if rescue_seed is None: rescue_seed=seed
        if o and not c:
            regressions+=1
            if regression_seed is None: regression_seed=seed
    d=(rescues-regressions)/n
    variance=((rescues+regressions)/n-d*d)*n/(n-1)
    half=196*sqrt(max(0,variance)/n)
    print("FROZEN_SIX_EARLY_HOLDOUT",start,n,"base_wins",controls,
          "rebalanced_wins",challengers,"rescues",rescues,
          "regressions",regressions,"paired_gain_pp",round(100*d,6),
          "paired_95half_pp",round(half,6),
          "first_rescue_seed",rescue_seed,
          "first_regression_seed",regression_seed,flush=True)


if __name__=="__main__":
    start=int(sys.argv[1]) if len(sys.argv)>1 else 98500000
    count=int(sys.argv[2]) if len(sys.argv)>2 else 100
    confirmation(start,count)
