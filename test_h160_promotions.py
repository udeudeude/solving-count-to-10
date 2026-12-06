"""H160 historical H157/H159 promotion replay, frozen across H191."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import (
    champion_standard, pre_h154_four, pre_h156_five, pre_h191_standard)
from h128_four_true_prior import CorrectedFourTeam
from h141_selfconsistent_five import H141TrueOpeningFive
from h154_reserve_four import H154ReserveFour
from h155_reserve_six import H155ReserveSix
from h156_reserve_five import H156ReserveFive
from h122_physical_posterior_six import CorrectedTeamSix

class H160Promotions(unittest.TestCase):
    def test_registry_preserves_immutable_old_champions(self):
        self.assertEqual(pre_h154_four(),CorrectedFourTeam(2,"initial"))
        self.assertEqual(pre_h156_five(),H141TrueOpeningFive("last",5000,2))
        self.assertEqual(pre_h191_standard(4),H154ReserveFour("reserve_triple_near",2))
        self.assertEqual(pre_h191_standard(5),H156ReserveFive("reserve_pair_crowded",5000,2))
        self.assertEqual(champion_standard(6),CorrectedTeamSix(10000,False,2))

    def check_original(self,n,seed,old,new,expected):
        hands=deal(n,Random(seed))
        self.assertEqual(tuple(map(len,hands)),(8,8,7,7) if n==4 else (30//n,)*n)
        result=[]
        for policy in (old,new):
            won,hist=play(hands,policy,Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,hist)>10,won)
            self.assertTrue(all(
                tuple(p for p,_ in moves)==tuple(seat for seat,h in enumerate(hands)
                                             if len(h)>r)
                for r,(_t,moves,_a) in enumerate(hist)))
            result.append(won)
        self.assertEqual(tuple(result),expected,(n,seed))

    def test_four_untouched_rescues_and_losses(self):
        for seed,outcomes in ((943400011,(False,True)),
                              (943400036,(True,False)),
                              (944400001,(False,True)),
                              (944400112,(True,False))):
            self.check_original(4,seed,pre_h154_four(),pre_h191_standard(4),outcomes)

    def test_five_untouched_rescues_and_losses(self):
        for seed,outcomes in ((946500010,(False,True)),
                              (946500016,(True,False)),
                              (947500001,(False,True)),
                              (947500032,(True,False))):
            self.check_original(5,seed,pre_h156_five(),pre_h191_standard(5),outcomes)

    def test_six_rejected_rescue_and_regression_witnesses(self):
        for seed,outcomes in ((946600008,(False,True)),
                              (946600002,(True,False)),
                              (947600002,(False,True)),
                              (947600003,(True,False))):
            self.check_original(6,seed,champion_standard(6),
                                H155ReserveSix("reserve_pair_crowded",10000,2),
                                outcomes)

if __name__=="__main__":
    unittest.main()
