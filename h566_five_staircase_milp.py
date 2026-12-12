"""H566 exact mixed-integer certificate for the FIVE rigid rank-pair staircase.

This is an aftergame full-hand oracle, NOT a legal private-hand strategy.
The template requires exactly one card from each pair (1,2),...,(9,10)
in every one of six rounds. Round g counts 2g+1, and round g+1
counts 2g+2. The template is STRICTER than ordinary victory.
SciPy/HiGHS optional dependency. A timeout is NOT an infeasibility proof.
"""
from collections import Counter
from random import Random
from h566_five_pair_math import validate_deal, forbidden_monopoly_witnesses


def original_deal(seed):
    deck = [r for r in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::5] for i in range(5)]


def staircase_schedule(hands, seconds=2.0):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import lil_matrix

    validate_deal(hands)
    if seconds <= 0:
        raise ValueError("positive time limit required")
    counts = [Counter(h) for h in hands]
    variables = [(s, r, t) for s in range(5)
                 for r in range(1, 11) if counts[s][r]
                 for t in range(6)]
    idx = {key: i for i, key in enumerate(variables)}
    rows, lo, hi = [], [], []

    def add(columns, lower=1, upper=1):
        rows.append({idx[key]: 1 for key in columns})
        lo.append(lower)
        hi.append(upper)

    # Each seat plays one card every row; all six copies in hand get used.
    for seat in range(5):
        for t in range(6):
            add([(s, r, u) for s, r, u in variables if s == seat and u == t])
        for rank in range(1, 11):
            if counts[seat][rank]:
                add([(s, r, t) for s, r, t in variables
                     if s == seat and r == rank], counts[seat][rank],
                    counts[seat][rank])

    # One card of EACH adjacent-rank pair in EACH row.
    for g in range(5):
        for t in range(6):
            add([(s, r, u) for s, r, u in variables
                 if (r-1)//2 == g and u == t])

    # Consecutive rank-pair staircase: all ten ranks count in chronological
    # sequence, with 1/2 at (rows0,1), 3/4 at (rows1,2), etc.
    for g in range(5):
        for rank, t in ((2*g+1, g), (2*g+2, g+1)):
            add([(s, r, u) for s, r, u in variables if r == rank and u == t])

    matrix = lil_matrix((len(rows), len(variables)), dtype=np.float64)
    for i, row in enumerate(rows):
        for j, value in row.items():
            matrix[i, j] = value
    result = milp(
        np.zeros(len(variables)), integrality=np.ones(len(variables)),
        bounds=Bounds(np.zeros(len(variables)), np.ones(len(variables))),
        constraints=LinearConstraint(matrix.tocsr(), lo, hi),
        options={"time_limit": seconds, "mip_rel_gap": 0.0})
    if result.x is None:
        return {"status": int(result.status), "schedule": None,
                "solver_message": result.message}
    schedule = [[None]*5 for _ in range(6)]
    for (s, rank, t), value in zip(variables, result.x):
        if value > 0.5:
            assert schedule[t][s] is None
            schedule[t][s] = rank
    assert all(None not in row for row in schedule)
    used = [Counter() for _ in range(5)]
    target = 1
    for t, row in enumerate(schedule):
        assert sorted((rank-1)//2 for rank in row) == list(range(5))
        for s, rank in enumerate(row):
            used[s][rank] += 1
        public = Counter(row)
        assert all(count == 1 for count in public.values())
        assert row.count(2*t+1) == 1 if t < 5 else True
        while target <= 10 and public[target] == 1:
            target += 1
    assert all(used[s] == counts[s] for s in range(5))
    assert target == 11
    return {"status": int(result.status), "schedule": schedule,
            "solver_message": result.message}


def physical_study(start=20601232000, games=10000, seconds=2.0):
    """Original physical FIVE deals, no reserved championship holdouts."""
    from collections import Counter
    import json
    results = Counter()
    witnesses = []
    for i in range(games):
        hands = original_deal(start+i)
        answer = staircase_schedule(hands, seconds)
        status = answer["status"]
        results[status] += 1
        if status != 0 and len(witnesses) < 10:
            witnesses.append({"seed": start+i, "status": status,
                              "hands": hands,
                              "simple_proof": forbidden_monopoly_witnesses(hands)})
    output = {"study": "H566", "players": 5, "start": start, "games": games,
              "statuses": dict(sorted(results.items())),
              "exceptions": witnesses, "rainbow_and_pair_balanced": True,
              "not_an_unrestricted_winning_solver": True,
              "not_a_legal_private_hand_strategy": True,
              "no_championship_holdouts": True}
    print("H566_STAIRCASE " + json.dumps(output, sort_keys=True), flush=True)
    return output


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--start", type=int, default=20601232000)
    p.add_argument("--games", type=int, default=5000)
    p.add_argument("--timeout", type=float, default=2.0)
    args = p.parse_args()
    physical_study(args.start, args.games, args.timeout)
