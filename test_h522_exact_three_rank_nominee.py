"""H522 two independent exact math methods, all FOUR role placements."""
import unittest
from fractions import Fraction
from h522_exact_three_rank_nominee import (
    HAND_SIZES,H519_GROUPS,FOUR_OPTIMAL,sequential_probability,
    labelled_partition_probability,four_chart_atlas,
    forced_filler_probability,verified_report)

class H522Tests(unittest.TestCase):
    def test_independent_enumerations_all_h519_variants(self):
        expected={
            4:Fraction(29769197,143071500),
            5:Fraction(26882957,150225075),
            6:Fraction(14735,78039)}
        for n in (4,5,6):
            a=sequential_probability(HAND_SIZES[n],H519_GROUPS[n])
            b=labelled_partition_probability(HAND_SIZES[n],H519_GROUPS[n])
            self.assertEqual(a,b)
            self.assertEqual(a,expected[n])

    def test_independently_derive_optimal_unequal_four(self):
        atlas=four_chart_atlas()
        self.assertEqual(len(atlas),12)
        self.assertEqual(max(atlas.values()),Fraction(1918342,8254125))
        self.assertEqual(min(atlas.values()),Fraction(13150193,71535750))
        self.assertEqual(atlas[FOUR_OPTIMAL],max(atlas.values()))
        self.assertLess(atlas[H519_GROUPS[4]],atlas[FOUR_OPTIMAL])
        for roles,analytic in atlas.items():
            self.assertEqual(labelled_partition_probability(HAND_SIZES[4],roles),
                             analytic)
        # Rank1 and rank3 sole-seat positions on both long hands;
        # designated rank2 dual-claimants on both short hands.
        for roles,p in atlas.items():
            if p==max(atlas.values()):
                self.assertEqual(set(roles[0]+roles[2]),{0,1})
                self.assertEqual(set(roles[1]),{2,3})

    def test_fallback_exact_and_success_bound(self):
        expected={4:Fraction(0),5:Fraction(0),6:Fraction(0)}
        # No decimal estimates: derive each exact hypergeometric event.
        from math import comb
        for n in (4,5,6):
            sizes=HAND_SIZES[n]
            expected[n]=sum((Fraction(comb(9,h),comb(30,h)) for h in sizes),
                            Fraction())
            self.assertEqual(forced_filler_probability(n),expected[n])
            self.assertLess(expected[n],Fraction(6,1000))
        self.assertTrue(verified_report())

    def test_forbid_invalid_three_or_fantasy_hand_shapes(self):
        with self.assertRaises(ValueError):
            sequential_probability((10,10,10),((0,),(1,),(2,)))
        with self.assertRaises(ValueError):
            labelled_partition_probability((8,8,7,7),((0,),(1,2),(2,3)))
        with self.assertRaises(ValueError):
            forced_filler_probability(3)

if __name__=="__main__":
    unittest.main()
