"""H569: exact optimal-round theorem for all fully monopolized FIVE-player deals.

Each of five seats holds [a,a,a,b,b,b], with ten distinct ranks across
seats. The ten ranks form one of 9!! = 945 perfect matchings. The minimum
number of simultaneous rounds needed to count 1..10 equals one plus the
minimum number of integer boundaries hitting every matching-pair interval.

Proof: each rank counts in some round t[r], with nondecreasing t[r].
Rank a and b owned by the same seat must count in different rounds, so
there is a strict time boundary in [a,b-1]. Conversely any such boundary
set defines legal counting times. Reserve one a and one b in their distinct
designated rounds in each seat; fill other rows with up to two extra copies
of each. Each rank is unique across seats, so designated plays count.
This is a perfect-information existential proof, NOT a legal private policy.
"""
from collections import Counter
from itertools import combinations
from fractions import Fraction
from math import factorial
import json


def matchings(values=tuple(range(1, 11))):
    """Yield each unlabeled perfect matching of the ten distinct ranks once."""
    if not values:
        yield ()
        return
    a = values[0]
    for j in range(1, len(values)):
        b = values[j]
        rem = values[1:j] + values[j + 1:]
        for rest in matchings(rem):
            yield ((a, b),) + rest


def minimum_boundaries(pairs):
    """Earliest-right-end interval stabbing, proven minimal by greedy exchange."""
    intervals = sorted((b - 1, a) for a, b in pairs)
    chosen = []
    for end, start in intervals:
        if not any(start <= x <= end for x in chosen):
            chosen.append(end)
    return tuple(sorted(chosen))


def independent_brute_boundaries(pairs):
    """Skeptical exhaustive 2^9-case search; no dependence on greedy."""
    for size in range(1, 10):
        for cuts in combinations(range(1, 10), size):
            if all(any(a <= cut < b for cut in cuts) for a, b in pairs):
                return cuts
    raise AssertionError("every interval is nonempty")


def physical_hands(pairs):
    pairs = tuple(pairs)
    assert len(pairs) == 5
    assert set(r for pair in pairs for r in pair) == set(range(1, 11))
    return tuple(tuple([a] * 3 + [b] * 3) for a, b in pairs)


def winning_schedule(pairs, use_all_six=False):
    """Exact optimal-round winning rows, or all six legal rows if requested.

    Row items are in seat order. Result is an open-hands *offline* certificate.
    Playing the rows uses one card from each of the five seats per round.
    """
    hands = physical_hands(pairs)
    cuts = list(minimum_boundaries(pairs))
    minimum = len(cuts) + 1
    if use_all_six:
        extras = (b for b in range(1, 10) if b not in cuts)
        cuts += list(extras)[:5 - len(cuts)]
        cuts.sort()
    rounds = len(cuts) + 1
    time = lambda rank: 1 + sum(cut < rank for cut in cuts)
    rows = [[None] * 5 for _ in range(rounds)]

    for seat, (a, b) in enumerate(pairs):
        ta, tb = time(a) - 1, time(b) - 1
        assert ta != tb
        rows[ta][seat] = a
        rows[tb][seat] = b
        filler = [a, a, b, b]
        for row in rows:
            if row[seat] is None:
                row[seat] = filler.pop(0)
        assert len(filler) == 6 - rounds

    remaining = [Counter(hand) for hand in hands]
    target = 1
    progress = []
    for row in rows:
        assert len(row) == 5 and len(set(row)) == 5
        for seat, rank in enumerate(row):
            assert remaining[seat][rank] > 0
            remaining[seat][rank] -= 1
        while target <= 10 and row.count(target) == 1:
            target += 1
        progress.append(target)
    assert target == 11
    if use_all_six:
        assert all(not +hand for hand in remaining)
    return {"minimum_rounds": minimum, "winning_rounds": rounds,
            "boundaries": tuple(cuts),
            "rows": tuple(tuple(row) for row in rows),
            "progress": tuple(progress)}


def census():
    distribution = Counter()
    examples = {}
    total = 0
    for pairs in matchings():
        total += 1
        result = winning_schedule(pairs)
        winning_schedule(pairs, use_all_six=True)
        optimal = len(independent_brute_boundaries(pairs)) + 1
        assert result["minimum_rounds"] == optimal
        distribution[optimal] += 1
        examples.setdefault(optimal, pairs)
    assert total == 945
    expected = {2: 120, 3: 528, 4: 264, 5: 32, 6: 1}
    assert dict(distribution) == expected
    assert examples[6] == ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
    physical_probability = Fraction(
        113400 * factorial(6)**5 * factorial(3)**10, factorial(30))
    assert physical_probability == Fraction(7558272, 1511104682087)
    unique_six_probability = physical_probability / 945
    return {
        "study": "H569",
        "pure_monopoly_original_five_deal_probability": str(physical_probability),
        "unique_six_round_matching_original_probability": str(unique_six_probability),
        "unlabeled_pairings_exhaustively_proved": total,
        "labeled_seat_deals_by_permutation": total * 120,
        "minimum_rounds_distribution": dict(sorted(distribution.items())),
        "extremal_examples": {str(k): p for k, p in sorted(examples.items())},
        "only_pairing_requiring_all_six": examples[6],
        "all_945_minimal_and_six_row_schedules_win": True,
        "not_a_legal_private_hand_strategy": True,
        "original_deck_only": True,
    }


if __name__ == "__main__":
    print("H569_COMPLETE " + json.dumps(census(), sort_keys=True))