"""Independent exact two-round oracle upper-bound verification."""
import unittest
from random import Random
from book_oracle_gap import upper_bound, paired
from game import deal, play
from evolved_codebook import BookSix, forward
from exact_expectation import ExactExpectationDecision


class TestBookOracleGap(unittest.TestCase):
    def test_oracle_is_upper_bound_for_same_early_opening(self):
        book=BookSix()
        policies=(book,ExactExpectationDecision(book,"target"),forward())
        for seed in range(83699000,83699125):
            hands=deal(6,Random(seed))
            all_hist=[play(hands,p,trace=True) for p in policies]
            for win,hist in all_hist:
                self.assertTrue(not win or upper_bound(hands,hist))
            self.assertEqual(upper_bound(hands,all_hist[0][1]),
                             upper_bound(hands,all_hist[1][1]))

    def test_paired_no_difference(self):
        self.assertEqual(paired((1,0,1,0),(1,0,1,0)),(0,0,0,0))

    def test_conservation_single_seed(self):
        hands=deal(6,Random(4311))
        win,hist=play(hands,BookSix(),trace=True)
        self.assertTrue(not win or upper_bound(hands,hist))
if __name__=="__main__":
    unittest.main()
