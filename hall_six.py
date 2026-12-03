"""Exact OFFLINE two-round omniscient characterization, six-player STANDARD game.

Not a playable policy: this oracle inspects every private hand.

In round one exactly k=4,5,or 6 values must count; no other k can win
by round two. There are precisely two unused compulsory slots:

 k=4: round one counts 1..4 and has two fillers >=6, or TWO copies of 5
      that clash. Round two counts 5..10 with no filler.
 k=5: round one counts 1..5 plus one filler >=7; round two counts
      6..10 plus one obsolete filler <=5.
 k=6: round one counts 1..6; round two counts 7..10 plus TWO obsolete
      fillers <=6.

For each k, counted numbers have independent injective holder-to-number
matchings for each round. Filler choices are taken from the remaining
physical copies. This criterion is necessary and sufficient.
"""
from collections import Counter


def _matchings(hands, values):
    """Yield six-seat assignment tuples; None indicates an unused seat."""
    holders = {v: tuple(p for p, hand in enumerate(hands) if v in hand)
               for v in values}
    ordered = sorted(values, key=lambda v: (len(holders[v]), v))
    row = [None] * 6

    def visit(i, used):
        if i == len(ordered):
            yield tuple(row)
            return
        v = ordered[i]
        for p in holders[v]:
            if used & (1 << p):
                continue
            row[p] = v
            yield from visit(i + 1, used | (1 << p))
            row[p] = None

    yield from visit(0, 0)


def _fill(hands, k, first, second):
    remaining = [Counter(h) for h in hands]
    for p in range(6):
        for v in (first[p], second[p]):
            if v is not None:
                if remaining[p][v] < 1:
                    return None
                remaining[p][v] -= 1
    first, second = list(first), list(second)
    f1 = [p for p, v in enumerate(first) if v is None]
    f2 = [p for p, v in enumerate(second) if v is None]

    def take(p, values):
        for v in values:
            if remaining[p][v]:
                remaining[p][v] -= 1
                return v
        return None

    if k == 4:
        a, b = f1
        va = next((v for v in range(6, 11) if remaining[a][v]), None)
        vb = next((v for v in range(6, 11) if remaining[b][v]), None)
        if va is not None and vb is not None:
            first[a], first[b] = va, vb
        elif remaining[a][5] and remaining[b][5]:
            first[a] = first[b] = 5
        else:
            return None
    elif k == 5:
        a, b = f1[0], f2[0]
        first[a] = take(a, range(7, 11))
        second[b] = take(b, range(1, 6))
        if first[a] is None or second[b] is None:
            return None
    else:
        for p in f2:
            second[p] = take(p, range(1, 7))
            if second[p] is None:
                return None

    if any(v is None for v in first + second):
        raise AssertionError("unfilled two-round compulsory seat")
    schedule = (tuple(first), tuple(second))
    target = 1
    for moves in schedule:
        freq = Counter(moves)
        while target <= 10 and freq[target] == 1:
            target += 1
    if target != 11:
        raise AssertionError((k, hands, schedule))
    return schedule


def two_round_six(hands):
    """Return winning (round1, round2) seat vectors, else precisely None.

    Exhaustively explores the six-player two-round matching criterion;
    does not ever return UNKNOWN. All six players reveal once in each round.
    """
    if len(hands) != 6 or any(len(h) != 5 for h in hands):
        raise ValueError("six balanced five-card hands required")
    if Counter(v for h in hands for v in h) != Counter({
            v: 3 for v in range(1, 11)}):
        raise ValueError("invalid 30-card deck")
    for k in (6, 5, 4):
        # Only the set of first-round spare seats affects filler feasibility;
        # which LOW counting number fills the other seats does not.
        first_by_spares = {}
        for first in _matchings(hands, range(1, k + 1)):
            spares = tuple(p for p, v in enumerate(first) if v is None)
            first_by_spares.setdefault(spares, first)
            if k == 6:
                break
        for second in _matchings(hands, range(k + 1, 11)):
            for first in first_by_spares.values():
                result = _fill(hands, k, first, second)
                if result is not None:
                    return result
    return None
