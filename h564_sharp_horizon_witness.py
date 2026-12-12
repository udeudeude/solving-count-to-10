"""H564: sharp original STANDARD round limits for FOUR/FIVE/SIX.

For one legal adversarial physical deal in each count, EVERY open-hands
winning schedule must use ALL legal full rounds: 7/6/5. The lower bounds
are purely Hall-style pigeonhole interval certificates. Explicit physical
collision-free rows show each bound is achievable. No solver required.
"""
from collections import Counter
from random import Random

from game import play

# Inclusive consecutive rank intervals. Each forces at least one strict
# increase in the rounds at which successive ranks are first counted.
# Their edge sets [lo, hi) are disjoint and exactly R-1 intervals occur.
INTERVALS = {
    4: ((1, 2), (2, 4), (4, 5), (5, 7), (7, 9), (9, 10)),
    5: ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10)),
    6: ((1, 3), (3, 5), (6, 8), (8, 10)),
}

# Each row is in canonical seat order, full simultaneous one-card rows.
# They exhaust all 30 cards (FIVE/SIX) or use exactly 28 (FOUR).
# They were independently obtained by a complete integer scheduling model
# and can be verified WITHOUT trusting the solver or any external package.
WINNING_ROWS = {
    4: (
        (1, 4, 7, 10),
        (2, 3, 7, 10),
        (2, 4, 6, 8),
        (3, 5, 6, 9),
        (1, 5, 7, 9),
        (2, 4, 8, 9),
        (1, 5, 8, 10),
    ),
    5: (
        (1, 4, 6, 8, 9),
        (2, 3, 5, 7, 10),
        (1, 4, 5, 7, 10),
        (1, 3, 6, 7, 9),
        (2, 3, 5, 8, 9),
        (2, 4, 6, 8, 10),
    ),
    6: (
        (1, 2, 4, 6, 7, 10),
        (2, 3, 4, 6, 9, 10),
        (1, 3, 5, 6, 8, 9),
        (2, 4, 5, 7, 8, 9),
        (1, 3, 5, 7, 8, 10),
    )
}


def clustered_deal(n):
    if n not in (4, 5, 6):
        raise ValueError("one-card STANDARD only")
    sizes = (8, 8, 7, 7) if n == 4 else (30 // n,) * n
    original = [r for r in range(1, 11) for _ in range(3)]
    cursor = 0
    out = []
    for size in sizes:
        out.append(tuple(original[cursor:cursor + size]))
        cursor += size
    assert cursor == 30
    return tuple(out)


def verify_lower_bound(n):
    original = clustered_deal(n)
    interval_list = INTERVALS[n]
    need = 7 if n == 4 else 30 // n
    assert len(interval_list) == need - 1
    used_boundaries = set()
    evidence = []
    for lo, hi in interval_list:
        assert 1 <= lo < hi <= 10
        boundaries = set(range(lo, hi))
        assert not used_boundaries.intersection(boundaries)
        used_boundaries.update(boundaries)
        owners = {s for s, hand in enumerate(original)
                  if any(lo <= r <= hi for r in hand)}
        # To count all ranks in [lo,hi] in a single round needs
        # hi-lo+1 distinct seats; these cards are entirely held in
        # strictly fewer than that many original seats.
        assert len(owners) < hi - lo + 1
        evidence.append({"ranks": (lo, hi), "owners": sorted(owners),
                         "strict_increase_inside": tuple(sorted(boundaries))})
    return {"players": n, "round_lower_bound": 1 + len(interval_list),
            "proof_intervals": evidence, "hands": original}


def verify_winning_rows(n):
    original = clustered_deal(n)
    rows = WINNING_ROWS[n]
    remaining = [Counter(hand) for hand in original]
    target = 1
    progress = []
    for row in rows:
        assert len(row) == n and len(set(row)) == n
        for s, value in enumerate(row):
            assert remaining[s][value] > 0
            remaining[s][value] -= 1
        before = target
        counts = Counter(row)
        while target <= 10 and counts[target] == 1:
            target += 1
        progress.append((before, target))
    assert target == 11
    assert all(after <= 10 for _, after in progress[:-1])
    if n == 4:
        assert [sum(hand.values()) for hand in remaining] == [1, 1, 0, 0]
    else:
        assert all(not +hand for hand in remaining)

    def omniscient_reference(hand, current, history, seat, rng):
        action = rows[len(history)][seat]
        assert action in hand
        return action

    won, public = play(original, omniscient_reference, Random(0), trace=True)
    assert won and len(public) == len(rows)
    assert [(before, after) for before, _moves, after in public] == progress
    assert verify_lower_bound(n)["round_lower_bound"] == len(rows)
    return {"players": n, "minimum_rounds_proved": len(rows),
            "winning_rows": rows, "count_progress": progress,
            "permanent_four_surplus": (1, 1, 0, 0) if n == 4 else (),
            "zero_same_round_collisions": True}


if __name__ == "__main__":
    import json
    for players in (4, 5, 6):
        print("H564_LOWER " + json.dumps(verify_lower_bound(players),
                                         sort_keys=True))
        print("H564_WINNER " + json.dumps(verify_winning_rows(players),
                                          sort_keys=True))
