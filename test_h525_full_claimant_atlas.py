"""H525 skeptical exact original-deck fully exhaustive nominee group charts."""
import unittest
from fractions import Fraction
from itertools import product
from h525_full_claimant_atlas import (
    SIZES,exact_dp,exact_labelled,groups_from_labels,representative,
    complete_atlas,report)

class H525Tests(unittest.TestCase):
    def test_all_36_original_four_seat_charts_dual_implementation(self):
        probabilities=[]
        for labels in product(range(3),repeat=4):
            if set(labels)!={0,1,2}:continue
            chart=groups_from_labels(labels)
            a=exact_dp(SIZES[4],chart)
            b=exact_labelled(SIZES[4],chart)
            self.assertEqual(a,b)
            probabilities.append(a)
        self.assertEqual(len(probabilities),36)
        self.assertEqual(max(probabilities),Fraction(1918342,8254125))
        self.assertEqual(min(probabilities),Fraction(13150193,71535750))
        self.assertEqual(probabilities.count(max(probabilities)),6)

    def test_five_six_all_shapes_dual_implementation(self):
        expect={
            5:{(1,1,3):Fraction(4236511,40060020),
               (1,2,2):Fraction(26882957,150225075)},
            6:{(1,1,4):Fraction(669245,12018006),
               (1,2,3):Fraction(22580,182091),
               (2,2,2):Fraction(14735,78039)}}
        for n in (5,6):
            observed={}
            for a in range(1,n-1):
                for b in range(1,n-a):
                    c=n-a-b
                    groups=representative(n,(a,b,c))
                    dp=exact_dp(SIZES[n],groups)
                    labelled=exact_labelled(SIZES[n],groups)
                    self.assertEqual(dp,labelled)
                    observed[tuple(sorted((a,b,c)))]=dp
            self.assertEqual(observed,expect[n])

    def test_reject_illegal_deal_and_overlapping_charts(self):
        for sizes,groups in (
            ((8,8,8,6),((0,),(1,2),(3,))),
            ((8,8,7,7),((0,1),(1,2),(3,))),
            ((5,)*6,((0,),(1,2),(3,4))),
            ((7,7,8,8),((0,),(1,2),(3,)))):
            with self.assertRaises(ValueError):
                exact_dp(sizes,groups)
            with self.assertRaises(ValueError):
                exact_labelled(sizes,groups)

    def test_full_atlas_and_serialization(self):
        atlas=complete_atlas()
        self.assertEqual(atlas[4]["all_charts"],36)
        self.assertEqual(atlas[5]["group_size_classes"],6)
        self.assertEqual(atlas[6]["group_size_classes"],10)
        self.assertEqual(atlas[5]["all_charts_by_equal_seat_symmetry"],150)
        self.assertEqual(atlas[6]["all_charts_by_equal_seat_symmetry"],540)
        self.assertEqual(atlas[6]["global_optimum"],Fraction(14735,78039))
        self.assertEqual(set(report()),{"4","5","6"})

if __name__=="__main__":
    unittest.main()
