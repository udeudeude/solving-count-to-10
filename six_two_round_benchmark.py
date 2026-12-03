"""Exact six-player two-round omniscient prevalence and relaxation-gap audit.

Run: python -u six_two_round_benchmark.py --start 99500000 --sample 10000
Only six-player standard one-card games; no private information is given
to playable policies. The oracle deliberately sees all hands OFFLINE.
"""
import argparse
from collections import Counter
from random import Random
from time import monotonic

from counting_relaxation import relaxed_counting_bound
from game import deal
from hall_six import two_round_six


def run(start, sample):
    start_time = monotonic()
    stats = Counter()
    first_negative = None
    first_relaxation_gap = None
    for seed in range(start, start + sample):
        hands = deal(6, Random(seed))
        plan = two_round_six(hands)
        if plan is not None:
            stats["omniscient_2round_win"] += 1
            continue
        stats["omniscient_2round_impossible"] += 1
        lower, events = relaxed_counting_bound(hands)
        stats[f"negative_relaxed_bound_{lower}"] += 1
        if first_negative is None:
            first_negative = (seed, hands, lower)
        if lower <= 2:
            stats["counting_only_gap"] += 1
            if first_relaxation_gap is None:
                first_relaxation_gap = (seed, hands, events)
    print("SIX_TWO_ROUND_COHORT", "seeds", start, start + sample - 1,
          "sample", sample, "counts", dict(stats),
          "first_negative", first_negative,
          "first_relaxation_gap", first_relaxation_gap,
          "seconds", round(monotonic() - start_time, 2), flush=True)
    if sum(stats[k] for k in ("omniscient_2round_win",
                              "omniscient_2round_impossible")) != sample:
        raise AssertionError("incomplete cohort")
    return stats


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--start", type=int, default=99500000)
    p.add_argument("--sample", type=int, default=10000)
    a = p.parse_args()
    run(a.start, a.sample)
