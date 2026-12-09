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
            assert a in hand and b in hand
            assert (a <= 4) == (b <= 4), ("lower-rank authorization changed", seat, hand)
            if a <= 4:
                assert a == b, ("lower-rank action changed", seat, hand, a, b)
            data["rank_multisets"] += 1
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
                    denominator=SLOTS))


if __name__ == "__main__":
    print("H362_EXACT " + json.dumps(census(), sort_keys=True), flush=True)
