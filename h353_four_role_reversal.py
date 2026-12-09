"""H353: exact FOUR seven-round-original-deck first-three-rank nominee reversal.

Optimize ONLY the first simultaneous reveal, in the restricted H352 private
>=2-copy certificate and 1/2 rank singleton nominee, 1-2 rank3 nominees
class. No hidden opponent hands, no discussion after dealing. Exact physical
initial 8/8/7/7 capacities; this is NOT a full-game winning strategy.
"""
import json
from h352_three_rank_exact import DENOMINATOR, census

BASELINE = (0, 1, (0, 2))  # Earlier H352 optimizes rank3 with 1/2 fixed.
REVERSED = (2, 0, (1, 2))  # New global optimum over all rank1/2/3 assignments.


def solve_four():
    all_charts = []
    for first in range(4):
        for second in range(4):
            worlds, rows = census(4, first, second)
            assert worlds == 7978
            for rank3, metrics in rows:
                all_charts.append(((first, second, rank3), metrics))
    assert len(all_charts) == 16 * (4 + 6)
    best = {}
    for size in (1, 2):
        candidates = [(chart, m) for chart, m in all_charts
                      if len(chart[2]) == size]
        highest = max(m["all3"] for _, m in candidates)
        winners = sorted(chart for chart, m in candidates
                         if m["all3"] == highest)
        best[size] = {
            "max_all3": highest,
            "best_assignments": [
                [a, b, list(c)] for a, b, c in winners],
            "total_chart_assignments": len(candidates),
        }
    records = dict((chart, m) for chart, m in all_charts)
    before, after = records[BASELINE], records[REVERSED]
    assert after["all3"] == best[2]["max_all3"]
    assert after["rank1"] < before["rank1"]
    assert after["first2"] < before["first2"]
    assert after["all3"] > before["all3"]
    return {
        "count": 4, "physical_original_30_slot_mass": DENOMINATOR,
        "frozen_rank1_0_rank2_1": {"roles": [0, 1, [0, 2]], **before},
        "optimal_global_two_rank3": {"roles": [2, 0, [1, 2]], **after},
        "best": best,
        "counterintuitive": "Rank1 and 1-to-2 fall, but 1-to-3 rises.",
        "scope": "first physical simultaneous reveal only, not full legal game"
    }


if __name__ == "__main__":
    print("H353_EXACT " + json.dumps(solve_four(), sort_keys=True), flush=True)
