"""First paired official-variant baselines, including intentionally strange tactics.

Run 20,000 seeded deals, as in the 2026-12-02 research log.
"""
from math import sqrt
from random import Random
from game import (deal, play, two_random, two_lowest, two_lowest_useful,
                  two_highest, two_frontier_and_highest,
                  two_frontier_and_oldest, two_role_rank, two_modulo)

POLICIES = [two_random, two_lowest, two_lowest_useful, two_highest,
            two_frontier_and_highest, two_frontier_and_oldest,
            two_role_rank, two_modulo]


def compare(policies=POLICIES, n=20000, seed=20261202, players=3, cards_per_turn=2):
    results = {p.__name__: [] for p in policies}
    for k in range(n):
        hands = deal(players, Random(seed + k))
        for policy in policies:
            result = play(hands, policy, Random(seed + 10000000 + k),
                          cards_per_turn=cards_per_turn)
            results[policy.__name__].append(int(result))
    baseline = results['two_lowest']
    z = 1.95996398454
    for name, scores in results.items():
        p = sum(scores)/n
        denominator = 1 + z*z/n
        center = (p + z*z/(2*n))/denominator
        spread = z*sqrt(p*(1-p)/n + z*z/(4*n*n))/denominator
        diffs = [a-b for a, b in zip(scores, baseline)]
        mean = sum(diffs)/n
        mean_square = sum(d*d for d in diffs)/n
        se = sqrt(max(0, mean_square-mean*mean)/n)
        print(f'{name:27} wins {sum(scores):6}/{n}={p:.5f} '
              f'Wilson95 [{center-spread:.5f},{center+spread:.5f}] '
              f'paired vs lowest: {mean:+.5f} +/- {z*se:.5f}')
    return results


if __name__ == '__main__':
    compare()
