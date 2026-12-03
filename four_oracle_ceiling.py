"""Independent, deliberately UNPLAYABLE omniscient four-player endgame bound.

For any fixed six public rounds the 4-player standard game has residual hand
lengths 2,2,1,1. The only choices in the last two rounds are binary actions
from seats 0 and 1 in round seven; their final round-eight cards are forced.
Enumerate the four choice combinations using ACTUAL remaining hidden hands.
This is valid only as an external auditor; NEVER call it in a playable policy.

This bounds any policy that preserves the same first six rounds, even a
central planner seeing all remaining hands. It does NOT bound full-game
policies allowed to change those first six rounds.
"""
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from free_absence import FreeAbsence
from joint_bayes_four import JointFour, OneSeatControl


def independent_advance(target, cards):
    counts = Counter(cards)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def oracle_after_six(initial_hands, trace):
    if len(trace) <= 6:
        return trace[-1][2] > 10
    remaining = [list(hand) for hand in initial_hands]
    for before, plays, after in trace[:6]:
        for player, value in plays:
            remaining[player].remove(value)
    assert list(map(len, remaining)) == [2, 2, 1, 1]
    target = trace[5][2]
    for choice0, choice1 in product((0, 1), repeat=2):
        round7 = (remaining[0][choice0], remaining[1][choice1],
                  remaining[2][0], remaining[3][0])
        after7 = independent_advance(target, round7)
        if after7 > 10:
            return True
        round8 = (remaining[0][1-choice0], remaining[1][1-choice1])
        if independent_advance(after7, round8) > 10:
            return True
    return False


def evaluate(start, n=10000):
    base = FreeAbsence(4, 1, "all")
    one = OneSeatControl(base)
    joint = JointFour(base)
    old = single = both = optimal = early = 0
    for seed in range(start, start+n):
        hands = deal(4, Random(seed))
        old_win, original = play(hands, base, trace=True)
        a = play(hands, one)
        b = play(hands, joint)
        upper = oracle_after_six(hands, original)
        if (old_win or a or b) and not upper:
            raise AssertionError(("oracle failed to dominate", seed))
        old += old_win
        single += a
        both += b
        optimal += upper
        early += int(len(original) <= 6 and old_win)
    print("FOUR_OMNISCIENT_ENDGAME", start, n, "old", old,
          "single_seat", single, "joint", both, "oracle", optimal,
          "win_by_round6", early, "oracle_gap_from_joint", optimal-both,
          flush=True)
    return old, single, both, optimal


if __name__ == "__main__":
    for seed in (91400000, 91500000):
        evaluate(seed)
