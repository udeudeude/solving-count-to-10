"""Independent invariants for H311 exact original-deck geometry."""
import unittest
from math import comb
from h311_mosaic_combinatorics import (
    TOTAL,SIZES,EXPECTED,by_concrete_rank_one_slots,by_seat_multiplicity,verify)


class H311OriginalGeometry(unittest.TestCase):
    def test_two_independent_counts_and_denominator(self):
        self.assertEqual(TOTAL,11875500)
        for n in (4,5,6):
            self.assertEqual(sum(SIZES[n]),30)
            self.assertEqual(by_seat_multiplicity(n),EXPECTED[n])
            self.assertEqual(by_concrete_rank_one_slots(n),EXPECTED[n])

    def test_at_most_two_seats_have_low_rank_multiplicity(self):
        result=verify()
        for n,v in result.items():
            self.assertEqual(sum(v["concentrated_seats_distribution"].values()),TOTAL)
            self.assertEqual(set(v["concentrated_seats_distribution"]),{0,1,2})
            self.assertEqual(
                v["expected_concentrated_seats_numerator"] +
                v["expected_dispersed_seats_numerator"],n*TOTAL)
            self.assertEqual(v["at_least_one_concentrated_numerator"],
                             TOTAL-EXPECTED[n][0])

    def test_four_is_unequal_six_equal(self):
        self.assertEqual(SIZES[4],(8,8,7,7))
        self.assertEqual(SIZES[5],(6,6,6,6,6))
        self.assertEqual(SIZES[6],(5,5,5,5,5,5))


if __name__=="__main__":
    unittest.main()
