"""H611 independent exhaustive physical deck-slot oracle, not weighted-cut algebra.

For every primary STANDARD player count and each possible original exposed
seat, enumerate all 406 unordered actual residual physical card slot PAIRS.
A hypothetical public seat permission plus a privately certified same-seat
double claim wins the target uniqueness test iff both cards occupy one seat
or their seats have opposite permissions. Try every possible public mask.
Entirely independent of h611_weighted_holder_atlas.py.
"""
from itertools import combinations
import json


def independent(n, exposed):
    lengths = {4: [8, 8, 7, 7], 5: [6]*5, 6: [5]*6}[n][:]
    lengths[exposed] -= 1
    residual_positions = [seat for seat, k in enumerate(lengths)
                          for _ in range(k)]
    assert len(residual_positions) == 29
    actual_pairs = tuple(combinations(residual_positions, 2))
    assert len(actual_pairs) == 406
    results = []
    for mask in range(1 << n):
        hits = sum((a == b) or (((mask >> a) & 1) != ((mask >> b) & 1))
                   for a, b in actual_pairs)
        results.append(hits)
    peak = max(results)
    return {"players": n, "exposed": exposed, "maximum": peak,
            "denominator": len(actual_pairs),
            "optimal_masks": [i for i, x in enumerate(results) if x == peak]}


def all_results():
    correct = {4: [301, 301, 302, 302],
               5: [274]*5, 6: [266]*6}
    rows = []
    for n in (4, 5, 6):
        for exposed in range(n):
            x = independent(n, exposed)
            assert x["maximum"] == correct[n][exposed]
            assert 0 < len(x["optimal_masks"]) < (1 << n)
            rows.append(x)
    assert len(rows) == 15
    return rows


if __name__ == "__main__":
    print("H611_INDEPENDENT_PHYSICAL_SLOTS " +
          json.dumps(all_results(), sort_keys=True), flush=True)
