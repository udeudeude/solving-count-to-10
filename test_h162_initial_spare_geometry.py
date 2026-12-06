"""Independent skeptical original-deck combinatorial verification for H162."""
import unittest
from itertools import combinations
from fractions import Fraction
from h162_initial_spare_geometry import spare_probability,independent_spare_probability

class H162MathSkeptic(unittest.TestCase):
    def test_independent_polynomial_multiset_count(self):
        for h in range(1,31):
            self.assertEqual(spare_probability(h),independent_spare_probability(h),h)

    def test_exact_primary_variants(self):
        self.assertEqual(spare_probability(5),Fraction(445,1144))
        self.assertEqual(spare_probability(6),Fraction(3845,6617))
        self.assertEqual(spare_probability(7),Fraction(5321,7085))
        self.assertEqual(spare_probability(8),Fraction(6548,7475))
        self.assertLess(spare_probability(5),spare_probability(6))
        self.assertLess(spare_probability(6),spare_probability(7))
        self.assertLess(spare_probability(7),spare_probability(8))

    def test_five_card_exhaustive_physical_selections(self):
        eligible=backed=0
        for picks in combinations(range(30),5):
            # Three distinct physical copies of each rank are grouped.
            ranks=[p//3+1 for p in picks]
            if 1 not in ranks:continue
            eligible+=1
            backed+=any(ranks.count(rank)>=2 for rank in range(2,11))
        self.assertEqual(Fraction(backed,eligible),spare_probability(5))

    def test_invalid_sizes(self):
        for h in (0,-1,31):
            with self.assertRaises(ValueError):spare_probability(h)

if __name__=='__main__': unittest.main()
