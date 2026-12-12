"""H570: universal ONE-ROW-PERMUTATION closure of the H569 FIVE theorem.

For ANY pure-monopoly 5-seat deal, choose one rank from each seat
and ANY permutation of their card ownership. The resulting original
five-player deal has a guaranteed six-round open-hands win.

Start with six-row H569 interval-counting schedule. Reserve each seat's
selected rank in one COMMON row z (there must be a valid z, because only
five partner counting times are forbidden in six rows). Permute the row's
actions to reflect the exchanged ownership. The row rank multiset and
every other row remain unchanged, so all ten targets still count.

This is OFFLINE open-hands mathematics, not a private-information strategy.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial
import json

from h569_pure_monopoly_pair_transversal import (
    matchings, minimum_boundaries, physical_hands,
)

DERANGEMENTS = {0: 1, 1: 0, 2: 1, 3: 2, 4: 9, 5: 44}


def winning_permuted_schedule(pairs, selection, destination):
    """Return legal six rows for any one-card-per-seat permutation.

    'selection[s]' is one of the original two rank types in seat s.
    'destination[s]' is the receiving seat of that chosen physical card.
    Destination must permute 0..4, including fixed points if desired.
    """
    pairs = tuple(tuple(pair) for pair in pairs)
    hands = physical_hands(pairs)
    selection = tuple(selection)
    destination = tuple(destination)
    assert len(selection) == len(destination) == 5
    assert sorted(destination) == list(range(5))
    assert all(rank in pair for rank, pair in zip(selection, pairs))

    cuts = list(minimum_boundaries(pairs))
    cuts += [v for v in range(1, 10) if v not in cuts][:5 - len(cuts)]
    cuts.sort()
    assert len(cuts) == 5
    time = {rank: sum(cut < rank for cut in cuts)
            for rank in range(1, 11)}
    partner = [next(rank for rank in pair if rank != chosen)
               for pair, chosen in zip(pairs, selection)]
    prohibited = {time[rank] for rank in partner}
    available = [t for t in range(6) if t not in prohibited]
    assert available  # at most five prohibited rows among six
    common_row = available[0]

    base = [[None] * 5 for _ in range(6)]
    for seat, (a, b) in enumerate(pairs):
        assert time[a] != time[b]
        base[time[a]][seat] = a
        base[time[b]][seat] = b
        old = base[common_row][seat]
        assert old is None or old == selection[seat]
        base[common_row][seat] = selection[seat]
        stock = Counter(hands[seat])
        for row in base:
            if row[seat] is not None:
                stock[row[seat]] -= 1
                assert stock[row[seat]] >= 0
        for row in base:
            if row[seat] is None:
                card = next(rank for rank in (a, b) if stock[rank] > 0)
                row[seat] = card
                stock[card] -= 1
        assert all(not stock[r] for r in (a, b))
    assert all(len(set(row)) == 5 for row in base)

    changed_hands = [Counter(hand) for hand in hands]
    changed_rows = [row[:] for row in base]
    for source, rank in enumerate(selection):
        changed_hands[source][rank] -= 1
        changed_hands[destination[source]][rank] += 1
        changed_rows[common_row][destination[source]] = rank

    # Proof-critical equality: each simultaneous row has SAME VALUES.
    assert Counter(base[common_row]) == Counter(changed_rows[common_row])
    assert all(len(set(row)) == 5 for row in changed_rows)
    remaining = [stock.copy() for stock in changed_hands]
    target = 1
    for row in changed_rows:
        for seat, rank in enumerate(row):
            assert remaining[seat][rank] > 0
            remaining[seat][rank] -= 1
        while target <= 10 and row.count(target) == 1:
            target += 1
    assert target == 11
    assert all(not +stock for stock in remaining)
    return {
        "rows": tuple(tuple(row) for row in changed_rows),
        "hands": tuple(tuple(sorted(stock.elements())) for stock in changed_hands),
        "permuted_row": common_row,
        "minimum_original_rounds": len(minimum_boundaries(pairs)) + 1,
    }


def count_proved_deals():
    """Count DISJOINT five-seat hand classes with k transposed card owners.

    k=0: every seat has rank multiplicities (3,3).
    k=2..5: exactly k seats have (3,2,1), the others (3,3).
    The k split ranks each admit three distinct physical copy allocations.
    Rank-hand matrices are uniquely reversible: (3,2,1) identifies the
    original pair and singleton's source, (3,3) identifies the untouched pair.
    """
    total_physical_deals = factorial(30) // factorial(6)**5
    assert total_physical_deals * factorial(6)**5 == factorial(30)
    by_moved_seats = {}
    weighted = 0
    for k, derangements in DERANGEMENTS.items():
        rank_matrices = (945 * factorial(5) * comb(5, k)
                         * 2**k * derangements)
        physical_configurations = rank_matrices * 3**k
        by_moved_seats[k] = {
            "rank_hand_matrices": rank_matrices,
            "distinct_labeled_physical_deals": physical_configurations,
        }
        weighted += physical_configurations
    probability = Fraction(weighted, total_physical_deals)
    assert probability == Fraction(1355, 40430894504)
    assert sum(x["rank_hand_matrices"] for x in by_moved_seats.values()) == 264108600
    return {
        "study": "H570",
        "physical_five_player_original_deals_proved_winnable": weighted,
        "total_original_physical_deals": total_physical_deals,
        "class_probability_exact": str(probability),
        "by_moved_seats": by_moved_seats,
        "oracle_only": True,
        "no_untouched_champion_holdouts": True,
    }


def census_and_crosscheck():
    result = count_proved_deals()
    patterns = (
        (0, 1, 2, 3, 4),  # identity, k=0
        (1, 0, 2, 3, 4),  # transposition, k=2
        (0, 2, 3, 1, 4),  # three cycle, k=3
        (1, 2, 3, 4, 0),  # five cycle, k=5
    )
    count = 0
    for pairs in matchings():
        for selection in product(*pairs):
            for permutation in patterns:
                winning_permuted_schedule(pairs, selection, permutation)
                count += 1
    assert count == 945 * 32 * 4
    result["distinct_constructive_test_descriptions"] = count
    return result


if __name__ == "__main__":
    print("H570_COMPLETE " + json.dumps(census_and_crosscheck(),
                                       sort_keys=True))
