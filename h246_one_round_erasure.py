"""H246 exact original-deck one-round bit/erasure channel.

Proof concerns physical/legal channel availability, not complete-game wins.
The sender is a private-hand/public-target policy. The receiver sees only
the named sender's publicly attributed rank, NOT private eligibility.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from h245_one_round_channel import SIZES


def sender_action(own, public_target, bit):
    """Transmit on ROUND ONE after a publicly counted initial 1 and 2."""
    if public_target < 3 or bit not in (0,1):
        raise ValueError("early bit/erasure channel not active")
    ranks = set(own)
    if 1 in ranks and 2 in ranks:
        return (1,2)[bit]
    erasures = sorted(v for v in own if v >= 3)
    if not erasures:
        raise AssertionError("contradicts physical rank multiplicity")
    return erasures[0]


def receiver_decode(publicly_attributed_rank, public_target):
    if public_target < 3:
        return None
    if publicly_attributed_rank == 1:
        return 0
    if publicly_attributed_rank == 2:
        return 1
    if 3 <= publicly_attributed_rank <= 10:
        return None
    raise ValueError("not a physical rank")


def bounded_own_hands(size):
    """Physical residual multisets after the counted first-round 1 and 2."""
    if not 4 <= size <= 7:
        raise ValueError("unsupported first-round residual size")
    for hand in combinations_with_replacement(range(1,11), size):
        c = Counter(hand)
        if c[1] <= 2 and c[2] <= 2 and all(c[v] <= 3 for v in range(3,11)):
            yield hand


def verify_all_private_hands():
    totals = {}
    for players,sizes in SIZES.items():
        local = Counter()
        for size in sorted(set(length-1 for length in sizes)):
            for hand in bounded_own_hands(size):
                local[f"size_{size}_states"] += 1
                eligible = 1 in hand and 2 in hand
                if eligible:
                    local[f"size_{size}_eligible"] += 1
                else:
                    local[f"size_{size}_erasure"] += 1
                    if sum(v>=3 for v in hand)<2:
                        raise AssertionError("lack guaranteed erasure resources")
                for bit in (0,1):
                    out = sender_action(hand,3,bit)
                    if out not in hand:
                        raise AssertionError("card absent from sender hand")
                    if receiver_decode(out,3) != (bit if eligible else None):
                        raise AssertionError("public decoder false positive/negative")
                    local["checked_bit_calls"] += 1
        totals[players] = dict(sorted(local.items()))
    return totals


def verify_simultaneous_eligible_bound():
    """Exact placement check: 2 ones and 2 twos after initial round."""
    result = {}
    for players, sizes in SIZES.items():
        labels = tuple(s for s,n in enumerate(sizes) for _ in range(n-1))
        total = positive = max_eligible = 0
        for low1 in combinations(range(len(labels)), 2):
            a = {labels[pos] for pos in low1}
            used = set(low1)
            for low2 in combinations((j for j in range(len(labels))
                                      if j not in used), 2):
                b = {labels[pos] for pos in low2}
                eligible = len(a & b)
                total += 1
                positive += eligible > 0
                max_eligible = max(max_eligible, eligible)
                if eligible>2:
                    raise AssertionError("more than two eligible senders impossible")
        result[players] = (positive,total,max_eligible)
    return result


if __name__ == "__main__":
    import json
    print("H246_EXACT "+json.dumps(dict(
        hand_states=verify_all_private_hands(),
        labeled_placements=verify_simultaneous_eligible_bound()
    ),sort_keys=True))
