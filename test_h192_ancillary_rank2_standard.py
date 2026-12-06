"""Independent H192 physical-deal and exhaustive finite-occupancy checks."""
import unittest
from collections import Counter
from math import comb
from random import Random

from game import deal
from h192_ancillary_rank2_standard import (
    sizes, partitions, weighted_worlds, first_rank_charter, singleton_mass,
    rank_two_ancillarity, deviation_certificate,
    unilateral_full_table_certificate
)


class AncillaryRankTwoTests(unittest.TestCase):
    def test_original_one_card_source_physical_deal(self):
        for n in (4, 5, 6):
            self.assertEqual(sum(sizes(n)), 30)
            for seed in (1924000 + n, 1925000 + n, 1926000 + n):
                hands = deal(n, Random(seed))
                self.assertEqual(tuple(map(len, hands)), sizes(n))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v: 3 for v in range(1, 11)}))

    def test_rank_one_only_independent_enumeration(self):
        for n, known in ((4, 3108), (5, 2836), (6, 2560)):
            cap = sizes(n)
            charter = first_rank_charter(n)
            # Independent rank-one-only count; no rank-two labels or weights.
            direct = sum(
                __import__("math").prod(comb(cap[i], c) for i, c in enumerate(ones))
                for ones in partitions(3, n)
                if sum(charter[i, c, 0] for i, c in enumerate(ones) if c) == 1
            )
            self.assertEqual(direct, known)
            self.assertEqual(singleton_mass(weighted_worlds(n), charter),
                             known * comb(27, 3))

    def test_independence_of_rank_two_given_own_rank_one_count(self):
        self.assertEqual(tuple(rank_two_ancillarity(n) for n in (4, 5, 6)),
                         (320, 700, 1344))

    def test_all_one_or_two_local_signal_bit_changes(self):
        expected = {
            4: (400, 9090900, 32, 0, 0, -1470, 496, 0, 0, -2940),
            5: (1225, 8295300, 40, 0, 0, -720, 780, 0, 0, -1440),
            6: (3130, 7488000, 48, 0, 8, 0, 1128, 0, 26, 0),
        }
        for n in (4, 5, 6):
            got = deviation_certificate(n)
            observed = tuple(got[k] for k in (
                "world_count", "baseline_mass", "single_count",
                "single_positive", "single_equal", "single_max_delta",
                "pair_count", "pair_positive", "pair_equal", "pair_max_delta"))
            self.assertEqual(observed, expected[n])
            self.assertEqual(got["denominator"], comb(30, 3) * comb(27, 3))

    def test_full_contingent_unilateral_rank_two_codebooks(self):
        # Every one-seat 2^8 local table, including all multi-bit changes.
        for players, expected in ((4, (1024, 0, 4, 0)),
                                  (5, (1280, 0, 5, 0)),
                                  (6, (1536, 0, 36, 0))):
            outcome = unilateral_full_table_certificate(players)
            self.assertEqual(tuple(outcome[k] for k in (
                "total", "positive", "neutral", "best_delta")), expected)


if __name__ == "__main__":
    unittest.main()
