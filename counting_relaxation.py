"""Exact counting-only relaxation for 4/5/6-player STANDARD Count to 10.

An OFFLINE mathematical lower bound on rounds needed by ANY omniscient
schedule. It does NOT schedule the other twenty cards or inspect legal
players' hidden hands. Consequently equality with full-game feasibility is
a testable hypothesis, never a theorem inferred from this function alone.

Every number must have one uniquely revealed copy in its counting round.
Assign that copy to an initial holder, in numerical order. Within a round,
one player can contribute at most one counted number. A dynamic program
finds the minimum possible final round among all such assignments.

This bound is exact for that deliberately relaxed problem, not necessarily
for the original compulsory-play game.
"""
from collections import Counter
from functools import lru_cache


def relaxed_counting_bound(hands):
    """Return (minimum number of counting rounds, explicit counting events).

    Counting events have the form (number, player, 1-based round).
    The returned event schedule is a LOWER-BOUND certificate, not itself a
    legal full-game play: mandatory uncounted cards might obstruct it.
    """
    players = len(hands)
    if players not in (4, 5, 6):
        raise ValueError("only the standard prioritized variants are supported")
    if Counter(v for h in hands for v in h) != Counter({v: 3 for v in range(1, 11)}):
        raise ValueError("hands must partition the full thirty-card deck")
    if max(map(len, hands)) - min(map(len, hands)) > 1:
        raise ValueError("initial deal must be balanced")
    supports = [tuple(p for p, hand in enumerate(hands) if value in hand)
                for value in range(1, 11)]

    @lru_cache(maxsize=None)
    def best(value, most_recent):
        if value == 11:
            return max(most_recent), ()
        current = max(most_recent)
        answer = (10**9, ())
        for p in supports[value - 1]:
            round_no = max(current, most_recent[p] + 1)
            next_recent = list(most_recent)
            next_recent[p] = round_no
            finish, suffix = best(value + 1, tuple(next_recent))
            if finish < answer[0]:
                answer = (finish, ((value, p, round_no),) + suffix)
        return answer

    return best(1, (0,) * players)


def sorted_block_deal(players):
    """Deterministic adversarial allocation: consecutive deck slices by seat.

    Distinct from the normal shuffled round-robin deal, but still a valid
    balanced partition of the exact same thirty-card deck.
    """
    if players not in (4, 5, 6):
        raise ValueError(players)
    deck = [v for v in range(1, 11) for _ in range(3)]
    result = []
    for p in range(players):
        size = 30 // players + int(p < 30 % players)
        result.append(deck[:size])
        del deck[:size]
    assert not deck
    return result
