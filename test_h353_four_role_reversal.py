"""Independent skeptical H353 restricted-codebook global chart optimization."""
import unittest
from collections import Counter
from random import Random

from game import deal
from h352_three_rank_exact import DENOMINATOR, first_card
from h353_four_role_reversal import BASELINE, REVERSED, solve_four


class H353FourSeatRoleSkeptic(unittest.TestCase):
    def test_global_four_chart_and_counterintuitive_reversal(self):
        result = solve_four()
        self.assertEqual(result["physical_original_30_slot_mass"], 24036012000)
        self.assertEqual(result["best"][1]["total_chart_assignments"], 64)
        self.assertEqual(result["best"][2]["total_chart_assignments"], 96)
        self.assertEqual(result["best"][1]["max_all3"], 7485543408)
        self.assertEqual(result["best"][2]["max_all3"], 8075654944)
        before = result["frozen_rank1_0_rank2_1"]
        after = result["optimal_global_two_rank3"]
        self.assertEqual(before["all3"], 7939460816)
        self.assertEqual(after["all3"], 8075654944)
        self.assertEqual(before["rank1"], 18399981600)
        self.assertEqual(after["rank1"], 18192774600)
        self.assertEqual(before["first2"], 12721447200)
        self.assertEqual(after["first2"], 12617694936)
        self.assertLess(after["rank1"], before["rank1"])
        self.assertLess(after["first2"], before["first2"])
        self.assertGreater(after["all3"], before["all3"])
        self.assertEqual(after["rank3_triple"], 0)
        self.assertIn([2, 0, [1, 2]],
                      result["best"][2]["best_assignments"])

    def test_independent_original_full_deals_and_private_card_legality(self):
        arms = (BASELINE, REVERSED)
        accum = Counter()
        n = 2500
        for seed in range(n):
            physical = deal(4, Random(14532000000 + seed))
            self.assertEqual(tuple(map(len, physical)), (8, 8, 7, 7))
            for a, b, three in arms:
                moves = [first_card(tuple(hand), seat, 4, three, a, b)
                         for seat, hand in enumerate(physical)]
                self.assertTrue(all(v in physical[seat] for seat, v in
                                    enumerate(moves)))
                counts = Counter(moves)
                self.assertTrue(all(counts[r] <= 2 for r in (1, 2, 3)))
                accum[(a, b, three)] += int(all(counts[r] == 1 for r in
                                                  (1, 2, 3)))
        # Independent physical shuffles are probabilistic diagnostic only.
        # The exact theorem above is proved by exhaustive integer counting.
        expected = {BASELINE: 7939460816/DENOMINATOR,
                    REVERSED: 8075654944/DENOMINATOR}
        for chart in arms:
            self.assertLess(abs(accum[chart]/n - expected[chart]), 0.035)


if __name__ == "__main__":
    unittest.main()
