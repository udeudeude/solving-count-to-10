"""Skeptical independent exact calculations for H527."""
import unittest
from fractions import Fraction
from h527_four_rank_atlas import SIZES,atlas,hypergeometric,labelled,exact_forced_filler

class H527Tests(unittest.TestCase):
    def test_all_24_four_and_14_equal_seat_shapes_double_checked(self):
        d=atlas()
        self.assertEqual(tuple(d[n]["total_labeled_charts"] for n in (4,5,6)),
                         (24,240,1560))
        self.assertEqual(tuple(d[n]["charts_or_shape_classes"] for n in (4,5,6)),
                         (24,4,10))
        self.assertEqual(d[4]["best"],d[4]["worst"])
        self.assertEqual(d[4]["best"],Fraction(21478639,156828375))
        self.assertEqual(d[5]["best"],d[5]["worst"])
        self.assertEqual(d[5]["best"],Fraction(31760593,393693300))
        self.assertEqual(d[6]["best"],Fraction(527190,8072701))
        self.assertEqual(d[6]["worst"],Fraction(89469395,2131193064))
        self.assertEqual(len(d[6]["best_groups"]),6)

    def test_unbalanced_six_bad_despite_extra_claimants(self):
        bad=((0,),(1,),(2,),(3,4,5))
        good=((0,1),(2,),(3,),(4,5))
        self.assertEqual(hypergeometric(SIZES[6],bad),labelled(SIZES[6],bad))
        self.assertLess(hypergeometric(SIZES[6],bad),
                        hypergeometric(SIZES[6],good))

    def test_reject_hidden_dealer_and_invalid_public_charts(self):
        for bad in (((),(1,),(2,),(3,)),
                    ((0,),(0,),(2,),(3,)),
                    ((0,),(1,),(2,),(4,))):
            with self.assertRaises(ValueError):
                hypergeometric(SIZES[4],bad)
        with self.assertRaises(ValueError):
            labelled((7,8,7,8),((0,),(1,),(2,),(3,)))

    def test_exact_fallback_inclusion_exclusion(self):
        self.assertEqual(exact_forced_filler(4),Fraction(616,650325))
        self.assertEqual(exact_forced_filler(5),Fraction(134594,17298645))
        self.assertEqual(exact_forced_filler(6),Fraction(2022,60697))
        self.assertLess(exact_forced_filler(4),exact_forced_filler(5))
        self.assertLess(exact_forced_filler(5),exact_forced_filler(6))

if __name__=="__main__":
    unittest.main()
