"""Skeptical one-card, zero-error and actual-policy likelihood checks."""
from itertools import combinations, combinations_with_replacement
from random import Random
import unittest

from game import deal, play, lowest
from final_round_reservation import independent_replay
from adaptive_obsolete_beacon import (
    AdaptiveObsoleteBeacon, capacity_cohort, codewords, decode,
    full_cohort, occupancy_numerator, public_remaining,
    relay_slot_safe)


class AdaptiveObsoleteBeaconTests(unittest.TestCase):
    def test_hypergeometric_score_agrees_with_labeled_subsets(self):
        for na in (1, 2, 3):
            for nb in (1, 2, 3):
                N = na + nb + 4
                for h in range(1, N + 1):
                    literal = sum(
                        any(i < na for i in indices)
                        and any(na <= i < na + nb for i in indices)
                        for indices in combinations(range(N), h))
                    self.assertEqual(
                        literal, occupancy_numerator(N, h, na, nb),
                        (N, h, na, nb))

    def test_codebook_public_selection_and_depletion(self):
        for target in (3, 4, 5, 10):
            words = codewords(target, (), 4, "maxprob")
            self.assertEqual(words, (target - 2, target - 1))
            self.assertEqual(codewords(target, (), 4, "recent"), words)
            self.assertEqual(codewords(target, (), 4, "fixed"), (1, 2))
        history = ((1, ((0, 1), (1, 1), (2, 1), (3, 2), (4, 3)), 2),)
        self.assertEqual(public_remaining(history)[1], 0)
        self.assertIsNone(codewords(3, history, 4, "fixed"))
        self.assertEqual(codewords(4, history, 4, "recent"), (2, 3))

    def test_no_false_codewords_on_all_physical_four_card_multisets(self):
        initial = ((1, ((0, 7), (1, 1), (2, 2), (3, 3), (4, 4)), 5),)
        for mode in ("fixed", "recent", "maxprob"):
            policy = AdaptiveObsoleteBeacon(lowest, 5, 0, 1, mode, False)
            words = codewords(5, initial, 4, mode)
            for hand in combinations_with_replacement(range(1, 11), 4):
                if any(hand.count(v) > 3 for v in range(1, 11)):
                    continue
                normal = min(hand)
                chosen = policy(hand, 5, initial, 0, Random(0))
                self.assertIn(chosen, hand)
                eligible = (words is not None and normal < 5
                            and all(v in hand for v in words))
                self.assertEqual(chosen in words if words else False,
                                 eligible, (mode, hand, chosen, words))
                if eligible:
                    self.assertEqual(chosen, words[0] if 5 in hand else words[1])

    def test_unequal_four_late_slot_is_suppressed(self):
        # At r=4 the 8-card sender still has four cards, but a 7-card
        # opponent would have only two on r=5, possibly both target.
        # Without this public gate, the supposed collision-free relay
        # theorem would be false for FOUR STANDARD.
        self.assertFalse(relay_slot_safe(4, 0, 4))
        self.assertFalse(relay_slot_safe(4, 1, 4))
        self.assertTrue(relay_slot_safe(4, 0, 3))
        self.assertTrue(relay_slot_safe(4, 2, 3))
        self.assertTrue(relay_slot_safe(5, 0, 2))
        self.assertFalse(relay_slot_safe(5, 0, 3))
        self.assertTrue(relay_slot_safe(6, 0, 1))
        self.assertFalse(relay_slot_safe(6, 0, 2))
        prior = tuple((1, tuple((p, p+1) for p in range(4)), 1)
                      for _ in range(4))
        policy = AdaptiveObsoleteBeacon(lowest, 4, 0, 4, "fixed", True)
        self.assertEqual(policy((1, 2, 5, 6), 5, prior, 0, Random(0)), 1)
        fake = prior + ((5, tuple((p, p+1) for p in range(4)), 5),)
        self.assertIsNone(decode(fake, 4, 0, 4, "fixed"))

    def test_public_one_relays_without_opponents_private_hands(self):
        first = (1, ((0, 7), (1, 1), (2, 2), (3, 3), (4, 4)), 5)
        second = (5, ((0, 1), (1, 6), (2, 7), (3, 8), (4, 9)), 5)
        history = (first, second)
        policy = AdaptiveObsoleteBeacon(lowest, 5, 0, 1, "fixed", True)
        self.assertEqual(decode(history, 5, 0, 1, "fixed"), 1)
        self.assertEqual(policy((2, 5, 8, 9), 5, history, 0, Random(0)), 5)
        self.assertEqual(policy((5, 5, 7, 10), 5, history, 2, Random(0)), 7)
        self.assertNotEqual(policy((5, 5, 7, 10), 5, history, 2, Random(1)), 5)
        self.assertIsNone(decode((first,), 5, 0, 1, "fixed"))

    def test_paired_source_engine_capacity_census(self):
        for n in (4, 5, 6):
            stats = capacity_cohort(n, 486_900_000 + n * 1000, 12, audit=12)
            for mode in ("fixed", "recent", "maxprob"):
                self.assertEqual(stats[mode]["slots"] +
                                 stats[mode]["won_before_slot"], 12)
                self.assertEqual(stats[mode]["signals"] +
                                 stats[mode]["erasures"],
                                 stats[mode]["slots"])
                self.assertEqual(stats[mode]["one"] + stats[mode]["zero"],
                                 stats[mode]["signals"])
                self.assertEqual(stats[mode]["relay_activated"],
                                 stats[mode]["relay_guaranteed_progress"])

    def test_correctly_conditioned_full_game_smoke(self):
        for n, seed in ((5, 487_500_005), (6, 487_600_002)):
            wins = full_cohort(n, seed, 2, audit=2)
            self.assertEqual(len(wins["incumbent"]), 2)
            self.assertEqual(len(wins["maxprob_relay"]), 2)


if __name__ == "__main__":
    unittest.main()
