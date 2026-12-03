"""Exact public-action information audit for six-player STANDARD play.

Compare the evolved asymmetric BookSix opening with the simple forward clock,
holding the same physical deals fixed. This is an EXTERNAL INFORMATION
DIAGNOSTIC, NOT a legal strategy: the auditor reconstructs each seat's own
remaining cards from complete dealt hands *after* simulating the opening.

For each public three-round history and private two-card hand, the exact
posterior counts compatible assignments of the other 10 remaining cards.
The log2(113400/posterior.total) statistic measures how many extra bits
the PUBLIC ATTRIBUTABLE *choice behavior* rules out, beyond merely knowing
the publicly discarded multiset and one's own current cards.

This is NOT automatically the value of that information for winning. An
enormous posterior reduction can be too late or strategically irrelevant.
Three frozen exploratory cohorts 85200000, 85300000, 85400000, 400/800/800
deals were studied by an independently written local enumerator. New seeds
must be reserved before promoting any inference to a decision improvement.
"""
from collections import defaultdict
from math import sqrt
from random import Random
from game import deal, play
from evolved_codebook import BookSix, forward
from exact_belief import ExactPublicPosterior


def remaining_after_three(hands, history):
    left = [list(h) for h in hands]
    for _, moves, _ in history[:3]:
        for p,v in moves:
            assert v in left[p]
            left[p].remove(v)
    assert all(len(h) == 2 for h in left)
    return left


def per_deal_information(hands, policy):
    won, history = play(hands, policy, Random(0), trace=True,
                        cards_per_turn=1)
    if len(history) < 3:
        return None  # The game was already won. No fourth-round decision.
    prefix = history[:3]
    left = remaining_after_three(hands, prefix)
    bits = []
    for p in range(6):
        posterior = ExactPublicPosterior(policy,tuple(left[p]),prefix,p)
        assert 0 < posterior.total <= 113400
        bits.append(posterior.information_bits)
    return sum(bits)/6


def cohort(start, size):
    outcomes = defaultdict(list)
    skipped = 0
    for k in range(size):
        hands = deal(6,Random(start+k))
        a = per_deal_information(hands,forward())
        b = per_deal_information(hands,BookSix())
        if a is None or b is None:
            skipped += 1
            continue
        outcomes["forward"].append(a)
        outcomes["book"].append(b)
        outcomes["difference"].append(b-a)
    n = len(outcomes["difference"])
    assert n + skipped == size and n > 1
    diff = outcomes["difference"]
    mean = sum(diff)/n
    samplevar = sum((x-mean)**2 for x in diff)/(n-1)
    half = 1.96*sqrt(samplevar/n)
    print("SIX_INFORMATION",start,"N",n,"skipped_early_victory",skipped,
          "forward_mean_bits",round(sum(outcomes["forward"])/n,6),
          "book_mean_bits",round(sum(outcomes["book"])/n,6),
          "difference_bits",round(mean,6),
          "paired_95_half_bits",round(half,6),
          "positive",sum(x>0 for x in diff),
          "negative",sum(x<0 for x in diff),flush=True)
    return outcomes


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 85200000
    size=int(sys.argv[2]) if len(sys.argv)>2 else 80
    cohort(start,size)
