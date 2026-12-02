"""Independent preregistered validation of privately certified ownership.

Training in search_certificates.py used seeds 23010000..23010349 and
23020000..23022999. These holdouts were not used to select the policy.
Python standard library only; run `python certified_results.py`.
"""
from collections import Counter
from math import sqrt
from random import Random
from game import deal, play, two_time_division_singleton
from certified_policy import two_certified_four, two_owner_target_only

Z = 1.95996398454
POLICIES = (two_time_division_singleton, two_owner_target_only, two_certified_four)


def check_history(history):
    """Replay public reveal only, independent of engine's progress code."""
    need = 1
    for before, moves, after in history:
        assert before == need
        per_owner = {}
        counts = Counter()
        for owner, card in moves:
            assert 0 <= owner < 3 and 1 <= card <= 10
            per_owner.setdefault(owner, []).append(card)
            counts[card] += 1
        for cards in per_owner.values():
            assert len(cards) <= 2 and len(cards) == len(set(cards))
        while need <= 10 and counts[need] == 1:
            need += 1
        assert after == need
    return need > 10


def trial(n=20000, seed=23100000, trace_all=True):
    """Paired deals: identical shuffle for every deterministic policy."""
    wins = Counter()
    pairs = Counter()
    improvements = []
    regressions = []
    for offset in range(n):
        current_seed = seed + offset
        hands = deal(3, Random(current_seed))
        outcomes = []
        for policy in POLICIES:
            if trace_all:
                won, hist = play(hands, policy, trace=True, cards_per_turn=2)
                assert check_history(hist) == won
            else:
                won = play(hands, policy, cards_per_turn=2)
            outcomes.append(int(won))
            wins[policy.__name__] += won
        pairs[(outcomes[0], outcomes[2])] += 1
        if outcomes[2] > outcomes[0] and len(improvements) < 5:
            improvements.append(current_seed)
        if outcomes[2] < outcomes[0] and len(regressions) < 5:
            regressions.append(current_seed)
    print(f'Official 3-player 2-distinct-card: {n} paired deals, seeds {seed}..{seed+n-1}')
    for policy in POLICIES:
        w = wins[policy.__name__]
        p = w/n
        d = 1+Z*Z/n
        center = (p+Z*Z/(2*n))/d
        half = Z*sqrt(p*(1-p)/n + Z*Z/(4*n*n))/d
        print(f' {policy.__name__}: {w}/{n} = {100*p:.3f}% Wilson95 [{100*(center-half):.3f}%, {100*(center+half):.3f}%]')
    gained, lost = pairs[(0,1)], pairs[(1,0)]
    delta = (gained-lost)/n
    sem = sqrt(((gained+lost)/n-delta*delta)/n)
    print(f' champion minus prior: +{100*delta:.3f} percentage points +/- {100*Z*sem:.3f} (paired approximate 95%)')
    print(' improved',gained,'regressed',lost,'first gained seeds',improvements,'first regressed seeds',regressions)
    return wins, pairs


if __name__=='__main__':
    trial(seed=23100000)
    trial(seed=23200000)
