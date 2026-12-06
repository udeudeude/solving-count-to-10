"""H198 frozen-seed and source-engine skeptical checks, no holdout leakage."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h198_six_holdout import COUNT,SEEDS,paired_exact,verify_observed,cohort
from standard_champions import pre_h191_standard
from h196_bidirectional_six import H196BidirectionalSix

class SixHoldoutTests(unittest.TestCase):
    def test_frozen_seed_and_exact_paired(self):
        self.assertEqual(SEEDS,(1050600000,1051600000))
        self.assertEqual(COUNT,6000)
        self.assertEqual(paired_exact(0,0),1.0)
        self.assertEqual(paired_exact(0,5),.0625)
        self.assertEqual(paired_exact(4,4),1.0)
        with self.assertRaises(ValueError):cohort(123,1)

    def test_original_engine_and_no_foresight(self):
        for seed in (198601,198602,198603,198604):
            physical=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,physical)),(5,)*6)
            self.assertEqual(Counter(x for h in physical for x in h),
                             Counter({v:3 for v in range(1,11)}))
            traces=[]
            for policy in (pre_h191_standard(6),H196BidirectionalSix()):
                won,history=play(physical,policy,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                verify_observed(physical,history,won)
                traces.append(history)
            self.assertEqual(traces[0][:3],traces[1][:3])

    def test_unequal_four_and_five_still_source_legal(self):
        for players,expected in ((4,(8,8,7,7)),(5,(6,)*5)):
            for seed in (19841,19842):
                physical=deal(players,Random(seed))
                self.assertEqual(tuple(map(len,physical)),expected)
                won,history=play(physical,lambda h,t,hi,p,r:min(h),
                                 trace=True,cards_per_turn=1)
                verify_observed(physical,history,won)

if __name__=="__main__":
    unittest.main()
