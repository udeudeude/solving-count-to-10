"""H566 frozen 45 x 40 targeted FIVE rigid-staircase challenge.

Fix a player's entire six-card hand to AAA BBB for each unordered pair
of ranks A,B. Randomly distribute the 24 remaining physical cards.
Test only the overconstrained staircase template, NEVER unrestricted victory.
"""
from collections import Counter
from itertools import combinations
from random import Random
import json

from h566_five_pair_math import forbidden_monopoly_witnesses
from h566_five_staircase_milp import staircase_schedule


def targeted(games_per_pair=40, seed=20601214):
    rng = Random(seed)
    counts = Counter()
    by_pair = {}
    rare = []
    for a, b in combinations(range(1, 11), 2):
        pair_counts = Counter()
        for i in range(games_per_pair):
            rest = [r for r in range(1, 11) for _ in range(3)
                    if r not in (a, b)]
            rng.shuffle(rest)
            hands = [[a]*3 + [b]*3] + [
                rest[j*6:(j+1)*6] for j in range(4)]
            result = staircase_schedule(hands, seconds=2.0)
            status = result["status"]
            pair_counts[status] += 1
            counts[status] += 1
            if status != 0 and not forbidden_monopoly_witnesses(hands) and len(rare) < 5:
                rare.append({"pair": [a,b], "trial": i,
                             "hands": hands, "status": status})
        by_pair[f"{a},{b}"] = dict(pair_counts)
    out = {"study": "H566", "original_five_player": True,
           "seed": seed, "per_pair": games_per_pair,
           "deals": 45*games_per_pair,
           "status_count": dict(counts),
           "by_forced_pair": by_pair,
           "counterexamples_without_eight_basic_motifs": rare,
           "NOTE": "status=2 concerns rigid staircase only, NOT game impossibility",
           "no_championship_holdouts": True}
    print("H566_TARGETED " + json.dumps(out, sort_keys=True), flush=True)
    return out


if __name__ == "__main__":
    targeted()
