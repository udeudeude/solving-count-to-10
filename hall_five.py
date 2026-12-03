"""Exact Hall-marriage characterization of TWO-round FIVE-player wins.

OFFLINE omniscient theorem, NOT a legal policy (the players have hidden
hands and cannot consult this shared allocation after the deal).

THEOREM: A balanced five-player standard deal is winnable by the end of
round two if and only if BOTH of these bipartite graphs have perfect
matchings: values {1,...,5} to the five players who hold them, and values
{6,...,10} to the five players who hold them.

Proof: Exactly ten cards are played in two rounds, while ten different
numbers must advance the target. Therefore every revealed card must count
as a unique new required number, with 1..5 in the first round and 6..10
in the second. Each seat reveals once in each round. This is precisely
the two perfect-matching conditions. Conversely any pair of such matchings
gives an immediate two-round victory. Card copies not played are irrelevant
because victory ends the game.

This is a complete exact characterization, not merely a bound.
"""
from collections import Counter


def _perfect_matching(hands, numbers):
    """Return seat->number tuple, or None if Hall's condition fails."""
    options = {v: tuple(p for p, h in enumerate(hands) if v in h)
               for v in numbers}
    # Search rarer numbers first to save work. Distinct seat per number.
    ordered = sorted(numbers, key=lambda v: (len(options[v]), v))
    assignments = {}

    def match(i, used):
        if i == len(ordered):
            return True
        v = ordered[i]
        for p in options[v]:
            if p not in used:
                assignments[p] = v
                if match(i + 1, used | {p}):
                    return True
                del assignments[p]
        return False

    if not match(0, set()):
        return None
    return tuple(assignments[p] for p in range(5))


def two_round_five(hands):
    """Exact two-round omniscient witness, or None if mathematically impossible.

    The returned tuple contains two per-player simultaneous reveals. It
    consumes only ten cards because the game is won immediately.
    """
    if len(hands) != 5 or any(len(h) != 6 for h in hands):
        raise ValueError("requires five balanced standard hands of six")
    if Counter(v for h in hands for v in h) != Counter({
            v: 3 for v in range(1, 11)}):
        raise ValueError("not the complete thirty-card game")
    first = _perfect_matching(hands, range(1, 6))
    second = _perfect_matching(hands, range(6, 11))
    if first is None or second is None:
        return None
    if set(first) != set(range(1, 6)) or set(second) != set(range(6, 11)):
        raise AssertionError("invalid matching")
    return first, second
