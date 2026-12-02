"""Skeptical second pass on an independent 20,000 deals.

Validate public round history with an independent replay, measure directly
paired singleton gains and regressions, and expose reproducible losing deals.
"""
from collections import Counter
from math import sqrt
from random import Random
from game import deal, play, two_lowest, two_time_division, two_time_division_singleton

N = 20_000
SEED = 21600000


def verify_public_history(history):
    target = 1
    for before, choices, after in history:
        assert before == target
        frequency = Counter(v for _, v in choices)
        for player in set(p for p, _ in choices):
            cards = [v for who, v in choices if who == player]
            assert len(cards) <= 2 and len(cards) == len(set(cards))
        while target <= 10 and frequency[target] == 1:
            target += 1
        assert after == target
    return target > 10


def run(n=N, seed=SEED):
    wins = [0, 0, 0]
    paircounts = Counter()
    baseline_beats_champion = []
    first_failure = None
    delta_sum = delta_squared = 0
    policies = (two_lowest, two_time_division, two_time_division_singleton)
    for k in range(n):
        hands = deal(3, Random(seed + k))
        outcomes = []
        for policy in policies:
            won, history = play(hands, policy, trace=True, cards_per_turn=2)
            assert won == verify_public_history(history)
            outcomes.append(int(won))
        for i, outcome in enumerate(outcomes):
            wins[i] += outcome
        paircounts[(outcomes[1], outcomes[2])] += 1
        delta = outcomes[2] - outcomes[1]
        delta_sum += delta
        delta_squared += delta * delta
        if outcomes[0] and not outcomes[2] and len(baseline_beats_champion) < 3:
            baseline_beats_champion.append(seed + k)
        if not outcomes[2] and first_failure is None:
            first_failure = (seed + k, hands)
    difference = delta_sum / n
    se = sqrt(max(0, delta_squared/n - difference*difference) / n)
    print(f"Independent skeptical test: {n} deals, seeds {seed}..{seed+n-1}")
    print("Wins lowest, time division, time division + singleton:", wins)
    print("Paired table (time division, singleton):", sorted(paircounts.items()))
    print(f"Singleton incremental gain: {100*difference:+.3f} +/- {100*1.95996398454*se:.3f} percentage points (approx. 95%)")
    print("Lowest-two wins but champion loses, example seeds:", baseline_beats_champion)
    print("First losing deal seed and hands:", first_failure)
    if first_failure:
        _, hands = first_failure
        print("First loss trace:", play(hands, two_time_division_singleton, trace=True, cards_per_turn=2)[1])


if __name__ == "__main__":
    run()
