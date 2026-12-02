"""Privately certified numerical monopoly policy for official 3-player play.

Each playable agent sees only its own hand, previous public plays, the
current target, and its public player identity. No shared hidden state.
"""
from collections import Counter
from game import two_time_division_order


def certified_values(hand, target, history, horizon=4):
    """Safe-to-play numbers in [target, target+horizon): all copies still
    unplayed are in *this* hand, so no opponent can play that number.
    """
    local = Counter(hand)
    public = Counter(value for _, moves, _ in history for _, value in moves)
    return tuple(v for v in range(target, min(11, target + horizon))
                 if local[v] > 0 and local[v] + public[v] == 3)


def two_certified_four(hand, target, history, player, rng):
    """Move safely monopolized near-frontier cards ahead of ordinary rotation.

    Keep the time-rotation owner's current-target claim first, followed by
    certified numbers at most three above target, then the usual time-division
    fallback. When only one distinct card remains play one, as in the engine.
    """
    ordered = two_time_division_order(hand, target, history, player)
    public_round = len(history)
    lead = [target] if target in hand and (target - 1 + public_round) % 3 == player else []
    cert = certified_values(hand, target, history, horizon=4)
    priority = list(dict.fromkeys(lead + list(cert) + ordered))
    return tuple(priority[:min(2, len(priority))])


def two_owner_target_only(hand, target, history, player, rng):
    """A control: champion singleton rule plus assigned-target promotion."""
    order = two_time_division_order(hand, target, history, player)
    if target in hand:
        removed = sum(value == target for _, moves, _ in history for _, value in moves)
        if removed == 2 or (target - 1 + len(history)) % 3 == player:
            order = [target] + [v for v in order if v != target]
    return tuple(order[:min(2,len(order))])
