"""H563: exact (mixed-integer) full-information scheduler for 4/5/6 STANDARD.

Optional research dependency: scipy >= 1.11. It represents the complete
six-/seven-/five-row physical game, not a heuristic or private-hand policy.
A *feasible* result includes an independently replayable winning certificate.
An *infeasible* result is solver evidence for that single physical deal only;
a time limit is not an impossibility proof. Supports optional rainbow rows
(no duplicate numerical rank in a single simultaneous round).
"""
from collections import Counter
from random import Random
import argparse
import json

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

from game import deal


def exact_schedule(hands, rainbow=False, time_limit=12.0):
    n = len(hands)
    if n not in (4, 5, 6):
        raise ValueError("4/5/6 STANDARD, one card per active seat")
    rounds = 7 if n == 4 else 30 // n
    assert tuple(map(len, hands)) == (
        (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
    assert Counter(v for hand in hands for v in hand) == Counter(
        {v: 3 for v in range(1, 11)})
    if time_limit <= 0:
        raise ValueError("positive solver time limit required")

    # x[s,r,t]: seat s plays rank r+1 in row t (one of at most 3 copies).
    # y[r,t]: row t is a designated counting singleton for rank r+1.
    # The designated singleton times must occur in nondecreasing rank order.
    nx = n * 10 * rounds
    dim = nx + 10 * rounds
    def X(s, r, t):
        return (s * 10 + r) * rounds + t
    def Y(r, t):
        return nx + r * rounds + t

    rows, lows, highs = [], [], []
    def add(row, lower, upper):
        rows.append(row)
        lows.append(lower)
        highs.append(upper)

    for s in range(n):
        for t in range(rounds):
            add({X(s, r, t): 1 for r in range(10)}, 1, 1)
        for r in range(10):
            add({X(s, r, t): 1 for t in range(rounds)},
                0, hands[s].count(r + 1))

    if rainbow:
        for r in range(10):
            for t in range(rounds):
                add({X(s, r, t): 1 for s in range(n)}, 0, 1)

    for r in range(10):
        add({Y(r, t): 1 for t in range(rounds)}, 1, 1)
        for t in range(rounds):
            # If y=1, sum_s x=1. If y=0, rank use is unrestricted.
            add({**{X(s, r, t): 1 for s in range(n)},
                 Y(r, t): -1}, 0, np.inf)
            add({**{X(s, r, t): 1 for s in range(n)},
                 Y(r, t): n - 1}, -np.inf, n)

    for r in range(9):
        for t in range(rounds):
            add({**{Y(r, u): 1 for u in range(t + 1)},
                 **{Y(r + 1, u): -1 for u in range(t + 1)}}, 0, np.inf)

    matrix = lil_matrix((len(rows), dim), dtype=np.float64)
    for index, row in enumerate(rows):
        for column, value in row.items():
            matrix[index, column] = value
    result = milp(
        c=np.zeros(dim), integrality=np.ones(dim),
        bounds=Bounds(np.zeros(dim), np.ones(dim)),
        constraints=LinearConstraint(matrix.tocsr(), lows, highs),
        options={"time_limit": time_limit, "mip_rel_gap": 0.0})

    if result.x is None:
        return {"status": int(result.status), "solver_message": result.message,
                "rainbow_required": rainbow, "schedule": None}
    if result.status != 0:
        # A feasible incumbent is a usable witness, even if not proved optimal.
        pass

    schedule = []
    target = 1
    remaining = [Counter(h) for h in hands]
    for t in range(rounds):
        chosen = []
        for s in range(n):
            r_values = [r + 1 for r in range(10)
                        if result.x[X(s, r, t)] > 0.5]
            assert len(r_values) == 1
            value = r_values[0]
            assert remaining[s][value] > 0
            remaining[s][value] -= 1
            chosen.append(value)
        schedule.append(chosen)
        public = Counter(chosen)
        if rainbow:
            assert max(public.values()) <= 1
        while target <= 10 and public[target] == 1:
            target += 1
    assert target == 11, ("MILP designated counting witnesses misordered", schedule)
    assert sum(sum(h.values()) for h in remaining) == (2 if n == 4 else 0)
    if n == 4:
        assert [sum(remaining[s].values()) for s in range(4)] == [1, 1, 0, 0]
        assert all(not +remaining[s] for s in (2, 3))
    return {"status": int(result.status), "solver_message": result.message,
            "rainbow_required": rainbow, "schedule": schedule,
            "end_target": target}


def clustered(n):
    deck = [r for r in range(1, 11) for _ in range(3)]
    capacities = (8, 8, 7, 7) if n == 4 else (30 // n,) * n
    hands, offset = [], 0
    for cap in capacities:
        hands.append(deck[offset:offset + cap])
        offset += cap
    return hands


def run(n, games=100, rainbow=True, start=None, time_limit=8.0):
    if n not in (4, 5, 6) or not 1 <= games <= 200:
        raise ValueError("4/5/6, at most 200 new development deals per invocation")
    starts = {4: 20415700000, 5: 20415800000, 6: 20415900000}
    if start is None:
        start = starts[n]
    if start != starts[n]:
        raise ValueError("frozen development seeds only")
    status = Counter()
    witnesses = []
    for i in range(games):
        physical = deal(n, Random(start + i))
        result = exact_schedule(physical, rainbow, time_limit)
        status[result["status"]] += 1
        if result["status"] != 0 and len(witnesses) < 5:
            witnesses.append({"seed": start + i, "hands": physical, "result": result})
    output = {"players": n, "start": start, "games": games,
              "rainbow_required": rainbow,
              "statuses": dict(status), "unresolved_or_infeasible": witnesses,
              "open_hands_only": True, "not_a_universal_proof_for_four_or_five": True,
              "no_championship_holdouts": True}
    print("H563_COMPLETE " + json.dumps(output, sort_keys=True), flush=True)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, required=True, choices=(4, 5, 6))
    parser.add_argument("--games", type=int, default=100)
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--allow-duplicates", action="store_true")
    args = parser.parse_args()
    run(args.players, args.games, not args.allow_duplicates,
        time_limit=args.timeout)
