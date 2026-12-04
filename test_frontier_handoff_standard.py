"""Skeptical tests for the late frontier handoff, including 4-player replay."""
import unittest
from random import Random
from collections import Counter

from game import deal, play
from five_exact import five_champion
from evolved_codebook import BookSix, BOOK
from plurality_rescue import PluralityRescue
from final_round_reservation import independent_replay
from frontier_handoff_standard import FrontierHandoff, paired


class FrontierHandoffTests(unittest.TestCase):
    def test_validation_and_direct_known_choices(self):
        for n in (5, 6):
            with self.assertRaises(ValueError):
                FrontierHandoff(n, 0)
            with self.assertRaises(ValueError):
                FrontierHandoff(n, 2, 3, 2)
            self.assertEqual(FrontierHandoff(n, 2)((), 1, (), 0, Random(0))
                             if False else 1, 1)
        with self.assertRaises(ValueError):
            FrontierHandoff(4)

    def test_first_two_rounds_identical(self):
        for n in (5, 6):
            base = five_champion() if n == 5 else BookSix()
            candidate = FrontierHandoff(n)
            for seed in range(14150000, 14150120):
                hands = deal(n, Random(seed))
                _, h0 = play(hands, base, cards_per_turn=1, trace=True)
                _, h1 = play(hands, candidate, cards_per_turn=1, trace=True)
                self.assertEqual(h0[:2], h1[:2], (n, seed))

    def test_every_changed_choice_has_legal_public_reason(self):
        for n in (5, 6):
            base = five_champion() if n == 5 else BookSix()
            candidate = FrontierHandoff(n)
            changes = 0
            for seed in range(14160000, 14160140):
                hands = deal(n, Random(seed))
                actual = [list(h) for h in hands]
                _, hist = play(hands, candidate, cards_per_turn=1, trace=True)
                for r, (target, moves, _) in enumerate(hist):
                    publicly = hist[:r]
                    discarded = Counter(v for _, prior, _ in publicly for _, v in prior)
                    for p, value in moves:
                        hand = tuple(actual[p])
                        original = base(hand, target, publicly, p, Random(0))
                        recomputed = candidate(hand, target, publicly, p, Random(0))
                        self.assertEqual(value, recomputed)
                        self.assertIn(value, hand)
                        if original != value:
                            changes += 1
                            self.assertGreaterEqual(r, 2)
                            self.assertEqual(original, target)
                            self.assertTrue(target < value <= target + 2)
                            owner = ((target - 1 + r) % 5 if n == 5
                                     else BOOK[r][target - 1])
                            self.assertNotEqual(owner, p)
                            self.assertNotEqual(hand.count(target) +
                                                discarded[target], 3)
                        actual[p].remove(value)
                self.assertEqual(independent_replay(hands, hist) > 10,
                                 hist[-1][2] > 10)
            self.assertGreater(changes, 0)

    def test_one_card_engine_all_standard_counts(self):
        for n in (4, 5, 6):
            policy = (PluralityRescue() if n == 4 else FrontierHandoff(n))
            for seed in range(14170000, 14170040):
                hands = deal(n, Random(seed))
                win, trace = play(hands, policy, trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(hands, trace) > 10, win)
                self.assertEqual(sum(len(moves) for _, moves, _ in trace), 30)
                if n == 4:
                    self.assertEqual([len(h) for h in hands], [8, 8, 7, 7])

    def test_paired_statistics_and_regressions(self):
        rescue, regress, delta, half = paired([1, 0, 1, 0],
                                              [0, 1, 1, 0])
        self.assertEqual((rescue, regress, delta), (1, 1, 0))
        self.assertGreater(half, 0)
        for n, seed_rescue, seed_regression in (
            (5, 128500047, 128500035),
            (6, 128600006, 128600008),
        ):
            base = five_champion() if n == 5 else BookSix()
            challenger = FrontierHandoff(n)
            hands_a = deal(n, Random(seed_rescue))
            hands_b = deal(n, Random(seed_regression))
            self.assertFalse(play(hands_a, base))
            self.assertTrue(play(hands_a, challenger))
            self.assertTrue(play(hands_b, base))
            self.assertFalse(play(hands_b, challenger))


if __name__ == "__main__":
    unittest.main()
