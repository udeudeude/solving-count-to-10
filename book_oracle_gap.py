"""How much six-player salvage does the learned opening leave on the table?

An omniscient solver enumerates every choice of six simultaneous round-four
plays after the first three rounds are FROZEN. Its answer is an upper bound
on outcomes attainable using that opening and legal final two rounds,
NOT an implementable team policy, NOT a bound for alternative openings.
Real hidden hands are inspected only here, outside the playable policies.

Independent paired cohorts: 83600000 and 83700000, 3000 deals each.
"""
from collections import Counter
from math import sqrt
from random import Random
import sys
from game import deal, play
from evolved_codebook import BookSix, forward
from opening_six import OpeningSix
from exact_expectation import ExactExpectationDecision
from final_round_reservation import omniscient_two_round_possible, independent_replay

COHORTS = (83600000, 83700000)
SIZE = 3000


def upper_bound(hands, hist):
    if len(hist) <= 3:
        assert hist[-1][2] > 10
        return True
    left=[list(h) for h in hands]
    for before,moves,after in hist[:3]:
        for p,v in moves:
            left[p].remove(v)
    return omniscient_two_round_possible(left,hist[2][2])


def paired(new,old):
    n=len(new)
    assert n==len(old) and n>1
    rescue=sum(a and not b for a,b in zip(new,old))
    regress=sum(b and not a for a,b in zip(new,old))
    diff=(rescue-regress)/n
    var=((rescue+regress)/n-diff*diff)*n/(n-1)
    return rescue,regress,100*diff,196*sqrt(max(0,var)/n)


def cohort(start,n=SIZE,audit=45):
    policies={"forward": forward(),"four_exceptions": OpeningSix(),
              "book":BookSix(), "book_exact":
                  ExactExpectationDecision(BookSix(),"target")}
    actual={name:bytearray(n) for name in policies}
    oracle={name:bytearray(n) for name in ("forward","four_exceptions","book")}
    early=Counter()
    recoverable=Counter()
    target_rescues=Counter()
    for i in range(n):
        hands=deal(6,Random(start+i))
        histories={}
        for name,policy in policies.items():
            won,hist=play(hands,policy,trace=True,cards_per_turn=1)
            actual[name][i]=won
            histories[name]=hist
            if i<audit:
                assert (independent_replay(hands,hist)>10)==won
        for name in oracle:
            hist=histories[name]
            feasible=upper_bound(hands,hist)
            oracle[name][i]=feasible
            early[name]+=len(hist)<=3
            recoverable[name]+=feasible and not actual[name][i]
            if feasible and not actual[name][i] and len(hist)>3:
                target_rescues[(name,hist[2][2])]+=1
            assert not actual[name][i] or feasible
        # Learned exact has the very same first three rounds as learned
        # simple policy, so book's upper bound must subsume exact too.
        assert not actual["book_exact"][i] or oracle["book"][i]
    return actual,oracle,early,recoverable,target_rescues


def report(start,data):
    actual,oracle,early,recoverable,targets=data
    print("SIX_BOOK_ORACLE",start,"n",len(actual["book"]),
          "actual",{k:sum(v) for k,v in actual.items()},
          "two_round_ceilings",{k:sum(v) for k,v in oracle.items()},
          "early",dict(early),"salvage",dict(recoverable),flush=True)
    print("PAIRED_OMNISCIENT_BOOK_VS_FORWARD",
          paired(oracle["book"],oracle["forward"]),flush=True)
    print("PAIRED_BOOK_SIMPLE_VS_FORWARD",
          paired(actual["book"],actual["forward"]),flush=True)
    print("PAIRED_BOOK_EXACT_VS_SIMPLE",
          paired(actual["book_exact"],actual["book"]),flush=True)
    print("RECOVERABLE_BY_TARGET",dict(sorted(targets.items())),flush=True)


if __name__=="__main__":
    if "--cohort" not in sys.argv:
        raise SystemExit("Specify --cohort 83600000 or 83700000")
    start=int(sys.argv[sys.argv.index("--cohort")+1])
    if start not in COHORTS:
        raise SystemExit("Unregistered cohort")
    report(start,cohort(start))
