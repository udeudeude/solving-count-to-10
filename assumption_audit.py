"""Audit a material ambiguity: playing one when only one distinct value remains.

If a player holds multiple identical copies but no other value, the engine
plays just one copy; two distinct numbers cannot be selected.
"""
from random import Random
from game import deal, play, two_time_division_singleton

N = 10_000
SEED = 22000000


def run(n=N, seed=SEED):
    affected = wins_affected = total_wins = 0
    for k in range(n):
        hands = deal(3, Random(seed+k))
        forced_one = [False]
        def observed_policy(hand, target, history, player, rng):
            if len(hand) > 1 and len(set(hand)) == 1:
                forced_one[0] = True
            return two_time_division_singleton(hand, target, history, player, rng)
        won = play(hands, observed_policy, cards_per_turn=2)
        affected += int(forced_one[0])
        wins_affected += int(forced_one[0] and won)
        total_wins += int(won)
    print(f"Deals: {n}; seeds {seed}..{seed+n-1}")
    print(f"Deals with a duplicate-only hand requiring one-card fallback: {affected}")
    print(f"Wins among those deals: {wins_affected}")
    print(f"Total champion wins: {total_wins}")


if __name__ == '__main__':
    run()
