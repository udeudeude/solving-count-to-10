"""Exhaustive PHYSICAL first-hand audit for ranked-action inference.

Enumerate value-count vectors with 0..3 copies of each value; their
physical weights are the product of C(3, copies). This visits all
C(30,h) distinguishable-card subsets without enumerating millions
of redundant equal-valued physical subsets. Exact; no random draws.
"""
from collections import Counter
from math import comb
from reverse_clock import MovingClock
from rank_absence_standard import RankedAbsenceClock


def vectors(size, value=1, current=(), weight=1):
    if value == 11:
        if size == 0:
            yield current, weight
        return
    for copies in range(min(size, 3)+1):
        yield from vectors(
            size-copies, value+1, current+(copies,),
            weight*comb(3, copies))


def exact_seat(players, seat):
    if players not in (4,5,6) or not 0<=seat<players:
        raise ValueError("FOUR/FIVE/SIX STANDARD only")
    size = len(range(seat,30,players))
    old = MovingClock(players, reroute="all")
    new = RankedAbsenceClock(players, reroute="all")
    total = informative = missing_target = 0
    by_missing_value = Counter()
    distinct_hands = 0
    for counts, physical_weight in vectors(size):
        distinct_hands += 1
        hand = tuple(v for v,c in enumerate(counts,1) for _ in range(c))
        move = old(hand, 1, (), seat, None)
        if new(hand, 1, (), seat, None) != move:
            raise AssertionError("ranked clock changed first-round rule")
        public_one_move = ((1, ((seat, move),), 1),)
        original_absent = old.public_absences(public_one_move)[seat]
        improved_absent = new.public_absences(public_one_move)[seat]
        additional = improved_absent - original_absent
        remaining = list(hand)
        remaining.remove(move)
        if set(remaining) & additional:
            raise AssertionError(("unsound inferred absence", players,seat,hand,move,additional))
        total += physical_weight
        if additional:
            informative += physical_weight
            for value in additional:
                by_missing_value[value] += physical_weight
            if 1 in additional:
                missing_target += physical_weight
    if total != comb(30,size):
        raise AssertionError((players,seat,total,comb(30,size)))
    return (size, distinct_hands, total, informative,
            missing_target, dict(sorted(by_missing_value.items())))


def main():
    for players in (4,5,6):
        for seat in range(players):
            print("RANK_EXACT",players,seat,exact_seat(players,seat),
                  flush=True)


if __name__ == "__main__":
    main()
