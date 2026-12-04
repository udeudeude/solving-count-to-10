"""Exhaustively cross-check the exact nonowner-target-last first-round event."""
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random
import unittest

from claimant_relay_standard import ClaimantRelay


class FirstRoundReservationTheoremTests(unittest.TestCase):
    def test_4060_physical_placements_per_count(self):
        other_cards = [v for v in range(2, 11) for _ in range(3)]
        for n in (5, 6):
            policy = ClaimantRelay(n, "fixed", nonowner_target_last=True)
            designated = policy.starting(1, 0)
            checked = 0
            positive = 0
            for locations in combinations(range(30), 3):
                slots = set(locations)
                rest = iter(other_cards)
                deck = [1 if pos in slots else next(rest)
                        for pos in range(30)]
                hands = [tuple(deck[i::n]) for i in range(n)]
                expected = (1 in hands[designated]
                            or any(p != designated and hand.count(1) == 3
                                   for p, hand in enumerate(hands)))
                choices = [policy(hand, 1, (), p, Random(0))
                           for p, hand in enumerate(hands)]
                self.assertEqual(choices.count(1) == 1, expected,
                                 (n, locations, choices))
                checked += 1
                positive += int(expected)
            self.assertEqual(checked, comb(30, 3))
            self.assertEqual(positive, {5: 2116, 6: 1810}[n])

    def test_exact_first_round_probabilities(self):
        den = comb(30, 3)
        for n, numerator in ((5, 2116), (6, 1810)):
            s = 30 // n
            actual = Fraction(
                den - comb(30 - s, 3) + (n - 1) * comb(s, 3),
                den)
            self.assertEqual(actual, Fraction(numerator, den))


if __name__ == "__main__":
    unittest.main()
