"""H214 independent skeptics for legality, reproducibility and nonleakage."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h186_count_certificate_standard import SIZES
from h202_zero_claim_rescue_standard import H202ZeroClaimCharter
from h214_collateral_choice_standard import (
    H214Collateral, MODES, SEEDS, collateral, cohort)
from final_round_reservation import independent_replay


class H214Skeptic(unittest.TestCase):
    def test_local_multiset_choices(self):
        hand = (1, 2, 2, 3, 3, 7, 8, 9)
        self.assertEqual(collateral(hand, 9, 0, 4, "duplicate_low"), 2)
        self.assertEqual(collateral(hand, 9, 0, 4, "duplicate_high"), 3)
        self.assertEqual(collateral(hand, 2, 0, 4, "singleton_low"), 7)
        self.assertEqual(collateral(hand, 2, 0, 4, "singleton_high"), 9)
        self.assertEqual(collateral((1, 2, 5), 5, 0, 4,
                                    "duplicate_low"), 5)
        self.assertEqual(collateral((2, 2, 6), 2, 0, 4,
                                    "singleton_high"), 6)
        self.assertIn(collateral(hand, 9, 1, 4, "seat_diversity"), hand)

    def test_invalid_and_singleton_guard(self):
        self.assertRaises(ValueError, H214Collateral, 3, "duplicate_low")
        self.assertRaises(ValueError, H214Collateral, 6, "random")
        self.assertRaises(ValueError, collateral, (1, 2, 3), 1, 0, 4,
                          "singleton_low")
        self.assertRaises(ValueError, collateral, (2, 3), 3, 7, 4,
                          "singleton_low")
        self.assertRaises(ValueError, cohort, 4, 1301400000, 2)
        for p in (4, 5, 6):
            self.assertEqual(len(SEEDS[p]), 2)

    def test_one_card_original_deals_and_rank_one_claimants(self):
        for p in (4, 5, 6):
            fixed = H202ZeroClaimCharter(p)
            modes = [H214Collateral(p, m) for m in MODES]
            altered = Counter()
            for k in range(75):
                hands = deal(p, Random(1321400000 + 100*p + k))
                self.assertEqual(tuple(map(len, hands)), SIZES[p])
                first = [fixed(tuple(h), 1, (), s, Random(0))
                         for s, h in enumerate(hands)]
                claimants = [s for s, v in enumerate(first) if v == 1]
                for policy in modes:
                    novel = [policy(tuple(h), 1, (), s, Random(0))
                             for s, h in enumerate(hands)]
                    self.assertEqual([s for s, v in enumerate(novel)
                                      if v == 1], claimants)
                    for s, (h, orig, chosen) in enumerate(
                            zip(hands, first, novel)):
                        self.assertIn(chosen, h)
                        if orig != chosen:
                            altered[policy.mode] += 1
                            self.assertNotEqual(orig, 1)
                            self.assertNotEqual(chosen, 1)
                            self.assertEqual(chosen, collateral(
                                h, orig, s, p, policy.mode))
                    won, history = play(hands, policy, Random(k),
                                        trace=True, cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, history) > 10,
                                     won)
                    for rnd, (_before, moves, _after) in enumerate(history):
                        self.assertEqual(tuple(s for s, _v in moves),
                            tuple(s for s, h in enumerate(hands)
                                  if len(h) > rnd))
            for mode in MODES:
                self.assertGreater(altered[mode], 0)

    def test_tiny_independent_paired_sample(self):
        for p in (4, 5, 6):
            feasible, actual = cohort(p, SEEDS[p][0], 3, audit=3)
            self.assertEqual(set(feasible), set(actual))
            self.assertEqual(set(feasible), {"fixed", *MODES})
            for name in feasible:
                self.assertEqual(len(feasible[name]), 3)
                self.assertTrue(all(a <= b for a, b
                                    in zip(actual[name], feasible[name])))


if __name__ == "__main__":
    unittest.main()
