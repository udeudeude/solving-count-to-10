"""Exact minimum cross-player card swaps unlocking omniscient two-round play.

Starting from the pathological sorted-block deal, prove that ZERO or ONE
cross-hand swaps cannot make a two-round 5/6-player game possible, but TWO
can. Enumerate every distinct one-swap dealt state and supply a concrete
two-swap winning certificate. This is an OFFLINE structural experiment,
not a legal post-deal strategy. It examines all hidden hands intentionally.
"""
from collections import Counter

from counting_relaxation import sorted_block_deal
from hall_five import two_round_five
from hall_six import two_round_six


def swaps(hands):
    """Every nontrivial cross-seat swap of physical card positions."""
    for p in range(len(hands)):
        for q in range(p + 1, len(hands)):
            for i in range(len(hands[p])):
                for j in range(len(hands[q])):
                    if hands[p][i] != hands[q][j]:
                        yield (p, i, q, j)


def exchanged(hands, move):
    p, i, q, j = move
    result = [list(h) for h in hands]
    result[p][i], result[q][j] = result[q][j], result[p][i]
    return result


def canonical(hands):
    return tuple(tuple(sorted(hand)) for hand in hands)


def two_swap_distance(players):
    """Return exhaustive one-swap audit and first valid two-swap witness.

    status 'distance_two' PROVES the minimum is exactly two. A search
    without such a witness returns 'unresolved_beyond_two' rather than
    falsely declaring a global impossibility.
    """
    if players not in (5, 6):
        raise ValueError("five or six standard players required")
    source = sorted_block_deal(players)
    oracle = two_round_five if players == 5 else two_round_six
    if oracle(source) is not None:
        return {"status": "distance_zero", "distance": 0}
    distinct = {}
    for move in swaps(source):
        dealt = exchanged(source, move)
        distinct.setdefault(canonical(dealt), (move, dealt))
    first_wins = [(m, h) for m, h in distinct.values()
                  if oracle(h) is not None]
    if first_wins:
        return {"status": "distance_one", "distance": 1,
                "one_swap_classes": len(distinct),
                "one_swap_winnable": len(first_wins),
                "witness": (first_wins[0][0],),
                "hands": first_wins[0][1],
                "plan": oracle(first_wins[0][1])}

    for initial, after_first in distinct.values():
        for second in swaps(after_first):
            dealt = exchanged(after_first, second)
            plan = oracle(dealt)
            if plan is not None:
                if Counter(v for h in dealt for v in h) != Counter({
                        v: 3 for v in range(1, 11)}):
                    raise AssertionError("swap corrupted deck")
                return {"status": "distance_two", "distance": 2,
                        "one_swap_classes": len(distinct),
                        "one_swap_winnable": 0,
                        "witness": (initial, second),
                        "hands": dealt, "plan": plan}
    return {"status": "unresolved_beyond_two", "distance": None,
            "one_swap_classes": len(distinct), "one_swap_winnable": 0}


if __name__ == "__main__":
    for n in (5, 6):
        result = two_swap_distance(n)
        print("SORTED_BLOCK_EXACT_SWAP_DISTANCE", n, result, flush=True)
        if result["status"] != "distance_two":
            raise AssertionError("expected exact constructive distance two")
