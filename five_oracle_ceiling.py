"""Unplayable but exact five-player full-information last-two-round ceiling.

Freeze the five-player target-first champion through four rounds. After
four rounds every seat has exactly two cards. An omniscient central planner
can choose the fifth-round card for each of the five seats in 2**5 = 32
possible ways; the sixth and final round is forced. This is an external
diagnostic, NOT a legal player policy. The actual hidden hands are used
only in the auditor; no standard policy may call this function.

Reports a conditional upper bound for strategies preserving the first
four rounds, not a mathematical global-game bound.
"""
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from five_exact import five_champion, FiveExact


def independent_advance(target, values):
    seen = Counter(values)
    while target <= 10 and seen[target] == 1:
        target += 1
    return target


def omniscient_last_two(hands, history):
    if len(history) <= 4:
        return history[-1][2] > 10
    state = [list(h) for h in hands]
    for before, moves, after in history[:4]:
        for p, v in moves:
            state[p].remove(v)
    assert [len(hand) for hand in state] == [2] * 5
    required = history[3][2]
    for choices in product((0, 1), repeat=5):
        fifth = [state[p][choices[p]] for p in range(5)]
        next_target = independent_advance(required, fifth)
        if next_target > 10:
            return True
        sixth = [state[p][1-choices[p]] for p in range(5)]
        if independent_advance(next_target, sixth) > 10:
            return True
    return False


def evaluate(start, n=10000):
    base = five_champion()
    specialist = FiveExact(base, "target")
    old = new = oracle = early = 0
    for seed in range(start, start+n):
        hands = deal(5, Random(seed))
        won, history = play(hands, base, trace=True)
        exact = play(hands, specialist)
        possible = omniscient_last_two(hands, history)
        if (won or exact) and not possible:
            raise AssertionError(("omniscient ceiling contradiction", seed))
        old += won
        new += exact
        oracle += possible
        early += int(len(history) <= 4 and won)
    print("FIVE_OMNISCIENT_ENDGAME", start, n, "old", old,
          "single_specialist", new, "omniscient", oracle,
          "early_wins", early, "unrecovered_gap", oracle-new, flush=True)
    return old, new, oracle


if __name__ == "__main__":
    for seed in (82000000, 82100000):
        evaluate(seed)
