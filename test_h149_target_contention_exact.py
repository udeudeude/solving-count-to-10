"""Exhaustively verify H149 across the 30 labeled deal slots."""
import unittest
from math import comb
from h149_target_contention_exact import (
    SIZES, numerator, exhaustive_numerator, exact_probability)


class H149ProofChecks(unittest.TestCase):
    def test_exact_all_player_counts_and_fanouts(self):
        for players,sizes in SIZES.items():
            self.assertEqual(sum(sizes),30)
            for copies in (1,2,3):
                for fanout in range(1,players+1):
                    sponsors=tuple(range(fanout))
                    formula=numerator(sizes,sponsors,copies)
                    brute=exhaustive_numerator(sizes,sponsors,copies)
                    self.assertEqual(formula,brute,(players,copies,fanout))
                    self.assertTrue(0<=formula<=comb(30,copies))

    def test_specific_six_slot_probability_predictions(self):
        sizes=SIZES[6]
        self.assertEqual(numerator(sizes,(0,1),3),2320)
        self.assertEqual(numerator(sizes,(0,1,2),3),2055)
        self.assertEqual(numerator(sizes,(0,1,2),2),255)
        self.assertAlmostEqual(exact_probability(sizes,(0,1),3),
                               2320/4060)
        self.assertEqual(max(range(1,7),
            key=lambda f:exact_probability(sizes,tuple(range(f)),3)),2)
        self.assertEqual(max(range(1,7),
            key=lambda f:exact_probability(sizes,tuple(range(f)),2)),3)

    def test_four_and_five_have_different_optimal_fanout(self):
        self.assertEqual(max(range(1,5),
            key=lambda f:exact_probability(SIZES[4],tuple(range(f)),3)),1)
        self.assertEqual(max(range(1,6),
            key=lambda f:exact_probability(SIZES[5],tuple(range(f)),3)),2)

    def test_reject_invalid_physical_claim(self):
        with self.assertRaises(ValueError):
            numerator((6,6,6,6,6),(0,0),3)
        with self.assertRaises(ValueError):
            numerator((6,6,6,6,6),(0,),4)
        with self.assertRaises(ValueError):
            numerator((5,5,5),(0,),2)


if __name__=="__main__":
    unittest.main()
