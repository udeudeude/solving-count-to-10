"""Adversarial card-mixing experiment for omniscient early victories.

A deliberately sorted, valid balanced 30-card deal is subjected to random
cross-player card swaps. Every swap preserves deck multiplicities, player
hand sizes, and one-card-per-player rules. The same swap trajectory is
evaluated at predeclared checkpoints (paired disturbances).

Five players: exact two-round Hall theorem (hall_five).
Six players: exact two-round filler matching theorem (hall_six).
No actual player can see the complete hands: strictly an OFFLINE oracle.

This is an unusual 'percolation of matchability' hypothesis, not a proof
of a sharp phase transition and not a legal strategy.
"""
import argparse
from collections import Counter
from random import Random

from counting_relaxation import sorted_block_deal
from hall_five import two_round_five
from hall_six import two_round_six

CHECKPOINTS = (0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32)


def swap_path(players, seed, checkpoints=CHECKPOINTS):
    if players not in (5, 6):
        raise ValueError("only five- and six-player standard games")
    if tuple(sorted(set(checkpoints))) != tuple(checkpoints):
        raise ValueError("checkpoints must be sorted and distinct")
    rng = Random(seed)
    hands = sorted_block_deal(players)
    for t in range(max(checkpoints) + 1):
        if t in checkpoints:
            yield t, tuple(tuple(h) for h in hands)
        if t == max(checkpoints):
            break
        p, q = rng.sample(range(players), 2)
        i = rng.randrange(len(hands[p]))
        j = rng.randrange(len(hands[q]))
        hands[p][i], hands[q][j] = hands[q][j], hands[p][i]


def run(start=99750000, trials=1000):
    results = {}
    for players in (5, 6):
        counts = Counter()
        for i in range(trials):
            # Separate streams across counts while keeping checkpoints
            # on exactly the same physical-card permutation path.
            seed = start + players * 10000 + i
            for swaps, hands in swap_path(players, seed):
                oracle = two_round_five if players == 5 else two_round_six
                counts[swaps] += (oracle(hands) is not None)
        assert all(0 <= counts[t] <= trials for t in CHECKPOINTS)
        assert counts[0] == 0
        results[players] = {t: counts[t] for t in CHECKPOINTS}
        print("MATCHING_PERCOLATION", players,
              "start", start, "trials", trials,
              "wins_by_swap_count", results[players], flush=True)
    return results


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--start", type=int, default=99750000)
    p.add_argument("--trials", type=int, default=1000)
    a = p.parse_args()
    run(a.start, a.trials)
