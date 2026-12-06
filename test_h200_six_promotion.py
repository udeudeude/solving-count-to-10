"""H200: skeptical independent SIX promotion and frozen H126 witness checks."""
import unittest
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h196_bidirectional_six import H196BidirectionalSix
from h122_physical_posterior_six import CorrectedTeamSix
from h198_six_holdout import paired_exact,verify_observed
from standard_champions import champion_standard,pre_h191_standard,CHAMPION_EVIDENCE


class H200PromotionSkeptic(unittest.TestCase):
    def test_frozen_registry_and_gate_arithmetic(self):
        self.assertEqual(champion_standard(6),H196BidirectionalSix())
        self.assertEqual(pre_h191_standard(6),CorrectedTeamSix(10000,False,2))
        self.assertNotEqual(champion_standard(6),pre_h191_standard(6))
        self.assertIn("H196",CHAMPION_EVIDENCE[6][0])
        self.assertEqual(236+274,510)
        self.assertEqual(196+187,383)
        self.assertEqual((1355+1347)-(1315+1260),127)
        self.assertLess(paired_exact(510,383),0.01)

    def test_independent_physical_witnesses_and_no_private_hand_access(self):
        cases=((1050600006,False,True),(1050600066,True,False),
               (1051600007,False,True),(1051600014,True,False))
        for seed,old_expected,new_expected in cases:
            hands=deal(6,Random(seed))
            self.assertEqual(Counter(v for hand in hands for v in hand),
                             Counter({v:3 for v in range(1,11)}))
            histories=[]
            for policy,expected in ((pre_h191_standard(6),old_expected),
                                    (champion_standard(6),new_expected)):
                won,history=play(hands,policy,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(won,expected,seed)
                verify_observed(hands,history,won)
                self.assertEqual(independent_replay(hands,history)>10,won)
                histories.append(history)
            self.assertEqual(histories[0][:3],histories[1][:3])

    def test_unequal_four_and_five_standard_unchanged(self):
        for count,expected in ((4,(8,8,7,7)),(5,(6,6,6,6,6))):
            for seed in (20040,20041):
                hands=deal(count,Random(seed))
                self.assertEqual(tuple(map(len,hands)),expected)
                won,history=play(hands,champion_standard(count),
                                 Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                verify_observed(hands,history,won)

if __name__=="__main__":unittest.main()
