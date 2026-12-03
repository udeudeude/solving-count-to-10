"""Exploratory target-phase / stall-phase ownership search for STANDARD games.

The unorthodox hypothesis is that matching an ownership clock's rate to
public target advancement or stall streaks might beat rigid round time.
All policies see ONLY own cards and attributable prior public plays.
This script preserves a *negative* screen, not a validated new champion.

Training: 350 deals (4/5) or 200 (6); exploratory screen: 3,000 (4/5)
or 2,000 (6), all on disjoint seeds. The 12 highest training performers,
plus historical core and plain reverse clock, advance to screening.
DO NOT use the screen as an independent held-out validation.

Usage: python -u phase_clock_screen.py --players 6
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from game import deal, play


@dataclass(frozen=True)
class PhaseClock:
    players: int
    round_rate: int
    target_rate: int
    stall_rate: int = 0
    horizon: int = 1
    priority_target: int = 0
    ordering: int = 0
    value_block: int = 1

    def __call__(self, hand, target, history, player, rng):
        values = sorted(set(hand))
        stalled = 0
        for before, _, after in reversed(history):
            if before == after == target:
                stalled += 1
            else:
                break
        offset = (self.round_rate * len(history)
                  + self.target_rate * (target - 1)
                  + self.stall_rate * stalled)
        owner = lambda v: ((v - 1) // self.value_block + offset) % self.players == player
        if self.priority_target and target in hand and owner(target):
            return target
        public = Counter(v for _, moves, _ in history for _, v in moves)
        certified = [v for v in values if target <= v < target + self.horizon
                     and hand.count(v) + public[v] == 3]
        if certified:
            return certified[0]
        if self.ordering == 1:
            rank = lambda v: (0 if v == target and owner(v)
                              else 1 if v < target
                              else 2 if owner(v) else 3, v)
        elif self.ordering == 2:
            rank = lambda v: (0 if v < target else 1
                              if v >= target and owner(v) else 2, v)
        else:
            rank = lambda v: (0 if v >= target and owner(v)
                              else 1 if v < target and owner(v)
                              else 2 if v < target else 3, v)
        return min(values, key=rank)


def candidates(players):
    h = 1 if players == 4 else 3
    old = PhaseClock(players, 1, 0, horizon=h)
    reverse = PhaseClock(players, -1, 0, horizon=h)
    variants = {old, reverse}
    for a in (-3, -2, -1, 0, 1, 2, 3):
        for b in (-2, -1, 0, 1, 2):
            for horizon in (1, 3):
                variants.add(PhaseClock(players, a, b, horizon=horizon))
    for a in (-2, -1, 0, 1, 2):
        for b in (-1, 0, 1):
            for c in (-1, 0, 1):
                variants.add(PhaseClock(players, a, b, c, horizon=h))
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for block in (2, 3):
                variants.add(PhaseClock(players, a, b, horizon=h,
                                        value_block=block))
            for ordering in (1, 2):
                variants.add(PhaseClock(players, a, b, horizon=h,
                                        ordering=ordering))
    return old, reverse, sorted(variants, key=lambda p: (
        p.round_rate, p.target_rate, p.stall_rate, p.horizon,
        p.priority_target, p.ordering, p.value_block))


def evaluate(players, start, count, policies):
    hands = [deal(players, Random(start + i)) for i in range(count)]
    return {p: sum(play(h, p, cards_per_turn=1) for h in hands)
            for p in policies}


def run(players):
    old, reverse, variants = candidates(players)
    n_train, n_screen = ((200, 2000) if players == 6
                         else (350, 3000))
    start_train = 60500000 + players * 100000
    start_screen = 61500000 + players * 100000
    train = evaluate(players, start_train, n_train, variants)
    ranked = sorted(variants, key=lambda p: train[p], reverse=True)
    finalists = list(dict.fromkeys([old, reverse] + ranked[:12]))
    screen = evaluate(players, start_screen, n_screen, finalists)
    print("STANDARD", players, "candidate_count", len(variants),
          "train_n", n_train, "train_core", train[old],
          "train_reverse", train[reverse], flush=True)
    print("SCREEN", players, "start", start_screen, "n", n_screen,
          "core", screen[old], "reverse", screen[reverse], flush=True)
    for p in sorted(finalists, key=lambda p: screen[p], reverse=True):
        print(" ", screen[p], p, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    run(parser.parse_args().players)
