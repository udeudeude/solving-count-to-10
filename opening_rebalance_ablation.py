"""How much of the rebalanced six-player simple codebook is in round ONE?

Research-only ablation. The candidate was already frozen before the
untouched 985/986 holdouts. These new 987/988 cohorts examine *mechanism*,
not select or certify a revised empirical champion. All players see only
their own cards and attributable public history.
"""
from random import Random
from game import deal,play
from evolved_codebook import BOOK, BookSix, paired
from rebalanced_six import REBALANCED_BOOK
from opening_rebalance_parity import CandidateBook
from final_round_reservation import independent_replay
import sys


def policies():
    return {
        "original":BookSix(),
        "first_only":CandidateBook(REBALANCED_BOOK[:1]+BOOK[1:]),
        "first_two":CandidateBook(REBALANCED_BOOK[:2]+BOOK[2:]),
        "first_three":CandidateBook(REBALANCED_BOOK),
    }


def cohort(start,n,audit=24):
    choices=policies()
    wins={key:bytearray(n) for key in choices}
    for i in range(n):
        hands=deal(6,Random(start+i))
        traces={}
        for name,policy in choices.items():
            if i<audit:
                won,hist=play(hands,policy,trace=True,cards_per_turn=1)
                assert (independent_replay(hands,hist)>10)==won
                assert all(len(plays)==6 for _,plays,_ in hist)
                traces[name]=hist
            else:
                won=play(hands,policy,cards_per_turn=1)
            wins[name][i]=won
        if i<audit:
            assert traces["first_only"][:1]==traces["first_three"][:1]
            assert traces["first_two"][:2]==traces["first_three"][:2]
    for name in choices:
        if name=="original":continue
        r,l,d,h=paired(wins[name],wins["original"])
        rs,ls,ds,hs=paired(wins[name],wins["first_three"])
        print("EARLY_BOOK_ABLATION",start,n,name,
              "wins",sum(wins[name]),"base_wins",sum(wins["original"]),
              "vs_base_rescue",r,"regress",l,
              "paired_pp",round(d,5),"half_pp",round(h,5),
              "vs_full_gain_pp",round(ds,5),"vs_full_half_pp",round(hs,5),
              flush=True)
    return wins

if __name__=="__main__":
    start=int(sys.argv[1]) if len(sys.argv)>1 else 98700000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 120
    cohort(start,n)
