"""H362: exact rank1..4 pointwise invariance under adding H360 rank5 cover.

Compare actual H358 idle_cycle5 and H360 chain source policies for EVERY
physically possible original private FIVE-card SIX hand, separately by seat.
Weight every private hand with the exact 30-physical-card original-deck
multivariate hypergeometric probability, rather than an arbitrary uniform
rank-multiset prior. This is not full-game victory evidence.
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import comb, prod
from random import Random
import json

from h358_real_six_rank_four import H358Opening
from h360_five_rank_full_cover_six import H360Opening

SLOTS = comb(30, 5)


def cycle_only_bridge(hand, seat):
    """Control: old four-rank charter, but NEW high-rank cycle, rank5 unguarded.

    This separates the changed high fallback from the rank5 safety/priority.
    An exact counterfactual first-row comparison, NOT a full-game policy.
    """
    from h355_rank_four_firebreak import ROLES
    a, b, c, d = ROLES[6]
    nominees = ((a,), (b,), c, (d,))
    for rank in range(1, 5):
        if hand.count(rank) >= 2 or (rank in hand and seat in nominees[rank-1]):
            return rank
    available = (v for v in hand if v >= 5)
    return min(available, key=lambda v: ((v - 6 - seat) % 5, v))


def census():
    old = H358Opening("idle_cycle5")
    new = H360Opening("chain")
    by_seat = []
    examples = {}
    for seat in range(6):
        data = Counter()
        changed = defaultdict(int)
        for hand in combinations_with_replacement(range(1, 11), 5):
            counts = Counter(hand)
            if max(counts.values()) > 3:
                continue
            mass = prod(comb(3, counts[v]) for v in range(1, 11))
            b = old(hand, 1, (), seat, Random(0))
            a = new(hand, 1, (), seat, Random(0))
            middle = cycle_only_bridge(hand, seat)
            assert a in hand and b in hand and middle in hand
            assert (a <= 4) == (b <= 4), ("lower-rank authorization changed", seat, hand)
            if a <= 4:
                assert a == b, ("lower-rank action changed", seat, hand, a, b)
            data["rank_multisets"] += 1
            data["old_to_cycle_only_weight"] += mass * (b != middle)
            data["cycle_only_to_protected5_weight"] += mass * (middle != a)
            data["old_rank5_weight"] += mass * (b == 5)
            data["new_rank5_weight"] += mass * (a == 5)
            data["physical_deal_weight"] += mass
            if a != b:
                data["changed_multisets"] += 1
                data["changed_physical_weight"] += mass
                changed[str(b) + "_to_" + str(a)] += mass
                examples.setdefault("seat_" + str(seat), dict(
                    hand=list(hand), H358=b, H360=a))
        assert data["physical_deal_weight"] == SLOTS, (seat, data)
        by_seat.append(dict(seat=seat, **dict(data),
                            changed_by_rank=dict(sorted(changed.items()))))
    return dict(theorem="For every original 30-card SIX initial deal and EVERY seat, H358 idle_cycle5 and H360 chain select exactly the same first-row ranks1..4, so the complete first-row counting-through4 event is pointwise identical.", denominator_per_seat=SLOTS, by_seat=by_seat,
                examples=examples,
                expected_number_of_changed_first_row_seat_actions=dict(
                    numerator=sum(x["changed_physical_weight"] for x in by_seat),
                    denominator=SLOTS),
                decomposition={
                    "old_to_cycle_only":sum(x["old_to_cycle_only_weight"] for x in by_seat),
                    "cycle_only_to_protected_rank5":sum(x["cycle_only_to_protected5_weight"] for x in by_seat),
                    "total_old_to_new":sum(x["changed_physical_weight"] for x in by_seat),
                    "denominator_per_expected_seat_changes":SLOTS,
                    "warning":"NOT additive: the two interventions can cancel or interact; first four ranks invariant throughout",
                })


if __name__ == "__main__":
    print("H362_EXACT " + json.dumps(census(), sort_keys=True), flush=True)
