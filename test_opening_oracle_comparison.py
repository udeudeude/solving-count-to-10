"""Independent exact endgame feasibility checks for opening comparison."""
import unittest
from itertools import product
from random import Random
from evolved_codebook import BookSix
from game import deal,play
from opening_oracle_comparison import outcome,paired
from rebalanced_six import RebalancedSix
from seat_control_oracle import (
    remaining_after_opening,independent_replay,two_round_win,advance,
)
from sparse_rescue_oracle import minimum_edits

class OpeningOracleTests(unittest.TestCase):
    def test_one_card_engine_parity_and_oracle_control(self):
        for seed in range(101890000,101890030):
            hands=deal(6,Random(seed))
            for policy in (BookSix(),RebalancedSix()):
                actual,oracle,early,edits=outcome(hands,policy,True)
                self.assertLessEqual(actual,oracle)
                self.assertEqual(actual,int(edits==0))
                self.assertLessEqual(edits,7)
                self.assertIn(early,(0,1))

    def test_oracle_matches_independent_brute_force_fourth_round(self):
        for seed in range(101891000,101891020):
            hands=deal(6,Random(seed))
            for policy in (BookSix(),RebalancedSix()):
                actual,hist=play(hands,policy,trace=True,cards_per_turn=1)
                if len(hist)<4:continue
                h=hist[:3]
                remaining=remaining_after_opening(hands,h,3)
                baseline=[policy(hand,h[-1][2],h,p,Random(0))
                          for p,hand in enumerate(remaining)]
                choices=[tuple(sorted(set(hand))) for hand in remaining]
                brute=any(two_round_win(h[-1][2],remaining,picks)
                          for picks in product(*choices))
                minimum=minimum_edits(hands,policy,h,6)
                self.assertEqual(brute,minimum<=6)
                self.assertEqual(minimum==0,actual)

    def test_paired_identity_and_difference(self):
        self.assertEqual(paired(bytearray([1,0,1]),bytearray([1,0,1])),
                         (0,0,0.0,0.0))
        self.assertEqual(paired(bytearray([1,1,0]),bytearray([0,1,1]))[:2],
                         (1,1))

if __name__=="__main__":
    unittest.main()
