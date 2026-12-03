"""Independent dependency-free exact check of standard 4/5/6 deadlines.

Reproduction:
    python -u combinatorial_benchmark.py --sample4 600 --sample5 1000 --sample6 1000

All deals are generated afresh with the game's own deterministic shuffler.
Any uncertainty from the finite search node budget is reported as UNKNOWN,
never silently counted as a loss or a theorem.
"""
import argparse
from collections import Counter
from random import Random
from time import monotonic

from combinatorial_oracle import exact_matching_plan
from counting_relaxation import relaxed_counting_bound, sorted_block_deal
from game import deal


def run(start=99160000, sizes=(600, 1000, 1000), budget=200000):
    for n, size in zip((4, 5, 6), sizes):
        t = monotonic()
        block = sorted_block_deal(n)
        status, schedule, depth, nodes = exact_matching_plan(block, budget)
        print("PURE_ORACLE_BLOCK", n, "depth", depth,
              "status", status, "nodes", nodes, flush=True)
        if status is not True or depth != {4:7, 5:6, 6:5}[n]:
            raise AssertionError("invalid exact pathological certificate")
        counts = Counter()
        first_unknown = None
        first_gap = None
        hardest = (0, None)
        for seed in range(start, start + size):
            hands = deal(n, Random(seed))
            lower, _events = relaxed_counting_bound(hands)
            possible, witness, actual, nodes = exact_matching_plan(hands, budget)
            counts[("lower", lower)] += 1
            counts[("status", possible)] += 1
            if possible is True:
                counts[("depth", actual)] += 1
                if actual != lower:
                    counts["relaxation_gap"] += 1
                    if first_gap is None:
                        first_gap = (seed, hands, lower, actual)
            elif first_unknown is None:
                first_unknown = (seed, hands, lower, possible)
            if nodes > hardest[0]:
                hardest = (nodes, seed)
        print("PURE_ORACLE_COHORT", n, "seeds", start, start + size - 1,
              "results", dict(sorted(counts.items(), key=str)),
              "hardest_nodes_seed", hardest, "first_gap", first_gap,
              "first_unknown_or_impossible", first_unknown,
              "seconds", round(monotonic() - t, 2), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample4", type=int, default=600)
    ap.add_argument("--sample5", type=int, default=1000)
    ap.add_argument("--sample6", type=int, default=1000)
    ap.add_argument("--start", type=int, default=99160000)
    ap.add_argument("--node-budget", type=int, default=200000)
    args = ap.parse_args()
    run(args.start, (args.sample4, args.sample5, args.sample6),
        args.node_budget)
