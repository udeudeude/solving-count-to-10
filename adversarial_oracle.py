"""Adversarial allocation families for full-information Count to 10.

Separate from the exact integer-program oracle: rearranges complete dealt
hands by swaps between players, preserving the deck and hand sizes. Tests
whether clustering or dispersing copies across hands creates impossible deals.

OFFLINE omniscient diagnostic; not an after-deal playable strategy.
"""
from collections import Counter
from random import Random
from time import monotonic

from omniscient_oracle import omniscient_plan, shuffled_hands


def adversarial_hands(players, seed, mode, swaps=2500):
    if mode not in ("cluster", "disperse"):
        raise ValueError(mode)
    rng = Random(seed)
    hands = shuffled_hands(players, seed)
    counts = [Counter(h) for h in hands]
    for _ in range(swaps):
        p, q = rng.sample(range(players), 2)
        j, k = rng.randrange(len(hands[p])), rng.randrange(len(hands[q]))
        a, b = hands[p][j], hands[q][k]
        if a == b:
            continue
        pa, pb, qa, qb = counts[p][a], counts[p][b], counts[q][a], counts[q][b]
        improvement = ((pa - 1)**2 + (pb + 1)**2 + (qa + 1)**2
                       + (qb - 1)**2 - pa*pa - pb*pb - qa*qa - qb*qb)
        if ((improvement >= 0 if mode == "cluster" else improvement <= 0)
                or rng.random() < 0.0005):
            counts[p][a] -= 1
            counts[p][b] += 1
            counts[q][a] += 1
            counts[q][b] -= 1
            hands[p][j], hands[q][k] = b, a
    concentration = sum(c*c for hand in counts for c in hand.values())
    return hands, concentration


def run(sample=40, start=99030000):
    for players in (4, 5, 6):
        for mode in ("cluster", "disperse"):
            t = monotonic()
            statuses = Counter()
            score_min, score_max = 1000, 0
            counterexample = None
            for seed in range(start, start + sample):
                hands, score = adversarial_hands(players, seed, mode)
                result, _ = omniscient_plan(hands, time_limit=2.0)
                statuses[{True: "feasible", False: "proved_impossible",
                          None: "unknown"}[result]] += 1
                score_min = min(score_min, score)
                score_max = max(score_max, score)
                if result is False and counterexample is None:
                    counterexample = (seed, hands)
            print("ADVERSARIAL_ORACLE", players, mode, "seeds", start,
                  start + sample - 1, "statuses", dict(statuses),
                  "concentration_range", (score_min, score_max),
                  "first_impossible", counterexample,
                  "seconds", round(monotonic() - t, 2), flush=True)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=40)
    args = ap.parse_args()
    run(args.sample)
