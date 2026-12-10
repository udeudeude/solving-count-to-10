"""H368 independent loss-classification prerequisites."""
import unittest
from collections import Counter
from h368_original_loss_anatomy import (matching_possible, analyze, BLOCKS)
from game import deal, play
from random import Random

class H368Skeptic(unittest.TestCase):
    def test_capacity_certificate_not_a_sufficient_strategy(self):
        self.assertFalse(matching_possible(((1,2,3),(4,5),(6,7),(8,9)), 1))
        self.assertFalse(matching_possible(((8,9,10),(),(),()), 8))
        self.assertTrue(matching_possible(((8,9),(10,),()), 8))
        self.assertTrue(matching_possible(((5,9),(6,10),(7,8)), 5))

    def test_true_original_four_seven_rounds_no_eighth(self):
        for seed in range(10):
            original=deal(4,Random(36700000+seed))
            self.assertEqual(sorted(map(len,original)), [7,7,8,8])
            self.assertEqual(Counter(v for h in original for v in h),
                             Counter({i:3 for i in range(1,11)}))
            won,hist=play(original,
                lambda hand,t,p,s,r: min(hand),trace=True,cards_per_turn=1)
            self.assertLessEqual(len(hist),7)

    def test_frozen_original_block_guardrails(self):
        with self.assertRaises(AssertionError):
            analyze(3, 20243660000, 100)
        with self.assertRaises(AssertionError):
            analyze(4, BLOCKS[4]+42, 100)
        with self.assertRaises(AssertionError):
            analyze(6, BLOCKS[6], 99)

if __name__=="__main__":
    unittest.main()
