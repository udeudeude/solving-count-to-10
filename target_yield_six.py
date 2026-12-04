"""Deliberate first-round 10 sacrifice by the SIX target owner.

Counterintuitive, HUMAN-PLAYABLE candidate discovered by inspecting a legal
private rollout's first-round alternative. In SIX only, before dealing,
agree: seat 0 ordinarily follows BookSix, except if its first-round hand
has exactly one 1 and at least one 10, it plays a 10 instead of its
otherwise-appointed 1. All players follow BookSix thereafter.
A first-round 10 can never itself count (only six cards are played), so
this deliberately wastes a potentially valuable future card to avoid
colliding with another player's 1.

FOUR/FIVE variants here are explicitly negative-transfer controls and
NOT recommendations. All cards are selected using own hand, public
round/target and fixed predeal role. No hidden hands or conversation.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from plurality_rescue import PluralityRescue
from five_exact import five_champion
from evolved_codebook import BookSix


def control(players):
    if players == 4:
        return PluralityRescue()
    if players == 5:
        return five_champion()
    if players == 6:
        return BookSix()
    raise ValueError("STANDARD four, five, or six only")


@dataclass(frozen=True)
class SacrificeTen:
    players: int

    def __post_init__(self):
        control(self.players)  # Validate explicitly.

    def __call__(self, hand, target, history, player, rng):
        ordinary = control(self.players)(
            hand, target, history, player, rng)
        if (not history and target == 1 and player == 0
                and ordinary == 1 and hand.count(1) == 1
                and 10 in hand):
            return 10
        return ordinary


def paired(new, old):
    if len(old) != len(new) or len(old) <= 1:
        raise ValueError("paired successes required")
    n = len(old)
    rescue = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regress = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    effect = (rescue - regress) / n
    variance = ((rescue + regress) / n - effect * effect)*n/(n-1)
    return rescue, regress, 100*effect, 196*sqrt(max(0, variance)/n)


def cohort(players, start, count, audit=40):
    reference = control(players)
    alternative = SacrificeTen(players)
    old, new = bytearray(count), bytearray(count)
    first_rescue = first_regress = None
    changes = 0
    for i in range(count):
        seed = start+i
        hands = deal(players, Random(seed))
        if i < audit:
            a, hist_a = play(hands, reference, cards_per_turn=1, trace=True)
            b, hist_b = play(hands, alternative, cards_per_turn=1, trace=True)
            assert (independent_replay(hands, hist_a) > 10) == a
            assert (independent_replay(hands, hist_b) > 10) == b
            for hist in (hist_a, hist_b):
                assert all(len(moves) == sum(len(hand) > r for hand in hands)
                           for r, (_, moves, _) in enumerate(hist))
                # Every changed first round has only seat 0 change 1->10.
            orig = dict(hist_a[0][1])
            changed = dict(hist_b[0][1])
            assert all(orig[p] == changed[p] for p in range(1, players))
            assert changed[0] in (orig[0], 10)
            if changed[0] != orig[0]:
                assert orig[0] == 1 and hands[0].count(1) == 1
                assert 10 in hands[0]
        else:
            a = play(hands, reference, cards_per_turn=1)
            b = play(hands, alternative, cards_per_turn=1)
        old[i], new[i] = a, b
        if b and not a and first_rescue is None:
            first_rescue = seed
        if a and not b and first_regress is None:
            first_regress = seed
        # Only local opening information is involved in this check.
        changes += (reference(tuple(hands[0]), 1, (), 0, Random(0))
                    != alternative(tuple(hands[0]), 1, (), 0, Random(0)))
    r, l, delta, half = paired(new, old)
    print("SACRIFICE_TEN", players, start, count,
          "base", sum(old), "new", sum(new),
          "rescue", r, "regress", l,
          "first_turn_changes", changes,
          "paired_gain_pp", round(delta, 5),
          "paired_95_half_pp", round(half, 5),
          "first_rescue", first_rescue,
          "first_regression", first_regress, flush=True)
    return old, new


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4,5,6))
    ap.add_argument("start", type=int)
    ap.add_argument("count", type=int)
    args = ap.parse_args()
    cohort(args.players, args.start, args.count)
