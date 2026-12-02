"""Out-of-sample paired-deal evaluation of the official 3-player variant.

All strategies receive precisely the same 20,000 seeded deals. The last two
seed ranges used in exploratory search were 20261202 and 20500000; this range
(21000000 onward) was not used to select any candidates.
"""
from random import Random
from math import sqrt
from game import (deal, play, two_lowest, two_modulo, two_rotating_modulo,
                  two_time_division, two_time_division_singleton)

N = 20_000
SEED = 21000000
Z = 1.959963984540054
POLICIES = [two_lowest, two_modulo, two_rotating_modulo,
            two_time_division, two_time_division_singleton]


def run(n=N, seed=SEED):
    wins = [0] * len(POLICIES)
    sum_difference = [0] * len(POLICIES)
    squared_difference = [0] * len(POLICIES)
    for k in range(n):
        hands = deal(3, Random(seed + k))
        outcomes = [int(play(hands, policy, cards_per_turn=2))
                    for policy in POLICIES]
        for i, outcome in enumerate(outcomes):
            wins[i] += outcome
            difference = outcome - outcomes[0]
            sum_difference[i] += difference
            squared_difference[i] += difference * difference
    print(f"Official 3-player, 2-distinct-card variant: {n} paired deals, seeds {seed}..{seed+n-1}")
    for i, policy in enumerate(POLICIES):
        p = wins[i] / n
        denominator = 1 + Z*Z/n
        center = (p + Z*Z/(2*n)) / denominator
        radius = Z*sqrt(p*(1-p)/n + Z*Z/(4*n*n)) / denominator
        delta = sum_difference[i] / n
        delta_se = sqrt(max(0, squared_difference[i]/n - delta*delta) / n)
        print(f"{policy.__name__:30} {wins[i]:6}/{n} = {100*p:6.3f}% "
              f"Wilson95 [{100*(center-radius):6.3f}%, {100*(center+radius):6.3f}%] "
              f"paired vs lowest {100*delta:+6.3f} +/- {100*Z*delta_se:.3f} pp")
    return wins


if __name__ == "__main__":
    run()
