"""Research exact omniscient completion depth in standard 4/5/6-player games.

The exact mixed-integer scheduler is an EXTERNAL omniscient oracle. Real
players never receive complete hands; these results make no claims about
a playable distributed strategy. The independent counting-only dynamic
program ignores filler cards and supplies a mathematically valid lower
bound. Equality with the actual exact deadline solver is measured, NOT
assumed. All witnesses are independently replayed by the original oracle.

Reproduce with SciPy and NumPy installed:
    python -u completion_depth.py --sample4 600 --sample5 1000 --sample6 1000
"""
import argparse
from collections import Counter
from time import monotonic

from counting_relaxation import relaxed_counting_bound, sorted_block_deal
from omniscient_oracle import omniscient_plan, shuffled_hands


def exact_completion_depth(hands, time_limit=2.0):
    """Return (depth, witness, relaxed_bound, status).

    Status is "proved_minimal", "unknown", or "proved_impossible".
    On an unknown answer, no later feasible deadline licenses claiming
    minimality; preserve that uncertainty rather than guessing.
    """
    lower, _ = relaxed_counting_bound(hands)
    last = max(map(len, hands))
    for deadline in range(lower, last + 1):
        feasible, schedule = omniscient_plan(
            hands, time_limit=time_limit, count_by_round=deadline)
        if feasible is True:
            return deadline, schedule, lower, "proved_minimal"
        if feasible is None:
            return None, None, lower, "unknown"
    return None, None, lower, "proved_impossible"


def benchmark(start=99160000, sizes=(600, 1000, 1000), time_limit=2.0):
    for players, sample in zip((4, 5, 6), sizes):
        t0 = monotonic()
        pathological = sorted_block_deal(players)
        depth, witness, lower, status = exact_completion_depth(
            pathological, time_limit=max(5.0, time_limit))
        print("SORTED_BLOCK", players, "hands", pathological,
              "relaxed_lower_bound", lower, "exact_minimal_rounds", depth,
              "status", status, "witness", witness, flush=True)
        if (players, lower, depth, status) != (
            players, {4: 7, 5: 6, 6: 5}[players],
            {4: 7, 5: 6, 6: 5}[players], "proved_minimal"
        ):
            raise AssertionError("pathological-deal exact certificate mismatch")

        hist = Counter()
        first_gap = None
        first_unknown = None
        for seed in range(start, start + sample):
            hands = shuffled_hands(players, seed)
            result, schedule, lb, label = exact_completion_depth(
                hands, time_limit=time_limit)
            hist[("lower_bound", lb)] += 1
            hist[("status", label)] += 1
            if result is not None:
                hist[("minimum_rounds", result)] += 1
                if result > lb:
                    hist["relaxation_gap"] += 1
                    if first_gap is None:
                        first_gap = (seed, hands, lb, result)
            elif first_unknown is None:
                first_unknown = (seed, hands, lb, label)

        print("COMPLETION_DEPTH", players, "seeds", start,
              start + sample - 1, "sample", sample,
              "counts", dict(sorted(hist.items(), key=str)),
              "first_relaxation_gap", first_gap,
              "first_unknown_or_impossible", first_unknown,
              "seconds", round(monotonic() - t0, 2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample4", type=int, default=600)
    parser.add_argument("--sample5", type=int, default=1000)
    parser.add_argument("--sample6", type=int, default=1000)
    parser.add_argument("--start", type=int, default=99160000)
    parser.add_argument("--time-limit", type=float, default=2.0)
    a = parser.parse_args()
    benchmark(a.start, (a.sample4, a.sample5, a.sample6), a.time_limit)
