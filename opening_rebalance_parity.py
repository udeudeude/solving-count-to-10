"""Canonical-Python skeptical replay of early BookSix ownership search.

Accepts the printed 5x10 C++ table; compare only TRAINING/DEVELOPMENT cohorts.
Does not assign empirical-champion status or reinterpret these cohorts as
holdouts. Prior-action Bayesian models are NOT transferable without updates.
"""
from collections import Counter
from random import Random
import sys

from evolved_codebook import BookSix, BOOK, paired
from final_round_reservation import independent_replay
from game import deal, play


class CandidateBook:
    """One-card legal protocol independent of the C++ simulator."""
    def __init__(self, table):
        assert len(table)==5 and all(len(row)==10 for row in table)
        assert all(0<=v<6 for row in table for v in row)
        self.table=tuple(tuple(row) for row in table)

    def __call__(self, hand, target, history, player, rng):
        assert hand and 0<=player<6 and len(history)<5
        round_no=len(history)
        vals=sorted(set(hand))
        publicly_played=Counter(v for _, moves, _ in history for _,v in moves)
        cert=[v for v in vals if target<=v<target+3
              and hand.count(v)+publicly_played[v]==3]
        if cert:
            return cert[0]
        groups=(
            [v for v in vals if v>=target and self.table[round_no][v-1]==player],
            [v for v in vals if v<target and self.table[round_no][v-1]==player],
            [v for v in vals if v<target and self.table[round_no][v-1]!=player],
            [v for v in vals if v>=target and self.table[round_no][v-1]!=player]
        )
        return next(v for group in groups for v in group)


def read_book(filename):
    with open(filename,encoding="utf-8") as file:
        rows=[tuple(map(int,line.split())) for line in file if line.strip()]
    if len(rows)!=5 or any(len(row)!=10 for row in rows):
        raise ValueError("expected exactly five lines of ten owners")
    if rows[3:]!=list(BOOK[3:]):
        raise AssertionError("search changed protected late ownership rows")
    return CandidateBook(rows)


def compare(start,n,challenger,audit=30):
    incumbent=BookSix()
    old=new=rescues=regressions=0
    first_rescue=first_regression=None
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        original=play(hands,incumbent,cards_per_turn=1)
        if i<audit:
            changed,history=play(hands,challenger,cards_per_turn=1,trace=True)
            assert (independent_replay(hands,history)>10)==changed
            assert all(len(moves)==6 for _,moves,_ in history)
        else:
            changed=play(hands,challenger,cards_per_turn=1)
        old+=original;new+=changed
        rescues+=int(changed and not original)
        regressions+=int(original and not changed)
        if changed and not original and first_rescue is None: first_rescue=seed
        if original and not changed and first_regression is None: first_regression=seed
    from math import sqrt
    d=(rescues-regressions)/n
    variance=((rescues+regressions)/n-d*d)*n/(n-1)
    print("CANONICAL_EARLY_BOOK",start,n,"incumbent",old,"candidate",new,
          "rescue",rescues,"regression",regressions,
          "paired_pp",round(100*d,5),
          "paired_95half_pp",round(196*sqrt(max(variance,0)/n),5),
          "rescue_seed",first_rescue,"regression_seed",first_regression,
          flush=True)
    return old,new


def main():
    filename=sys.argv[1] if len(sys.argv)>1 else "best-book.txt"
    candidate=read_book(filename)
    # Independent exact-parity challenge on this otherwise untouched policy
    # implementation: the frozen base table must match BookSix move for move.
    base=CandidateBook(BOOK)
    for seed in range(98291000,98291040):
        hands=deal(6,Random(seed))
        a,trace_a=play(hands,base,trace=True,cards_per_turn=1)
        b,trace_b=play(hands,BookSix(),trace=True,cards_per_turn=1)
        assert a==b and trace_a==trace_b
    print("PASS independent Python implementation parity with BookSix on 40 deals",
          flush=True)
    for start,n in ((98300000,12000),(98400000,12000)):
        compare(start,n,candidate)

if __name__=="__main__":
    main()
