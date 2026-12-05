"""Promotion regression and original-engine evidence for H126/H127."""
import unittest
from random import Random
from final_round_reservation import independent_replay
from game import deal, play
from h122_physical_posterior_six import CorrectedTeamSix
from h124_correct_five import CorrectedChampionFive
from standard_champions import champion_standard, pre_h126_six, pre_h127_five

class CorrectedChampionPromotionTests(unittest.TestCase):
    def test_registry_and_immutable_historical_references(self):
        self.assertEqual(champion_standard(5), CorrectedChampionFive(2))
        self.assertEqual(champion_standard(6), CorrectedTeamSix(10000,False,2))
        self.assertNotEqual(champion_standard(5), pre_h127_five())
        self.assertNotEqual(champion_standard(6), pre_h126_six())

    def test_six_untouched_independent_rescue_and_regression(self):
        for seed, before, after in ((990600083,False,True),
                                     (990600064,True,False),
                                     (991600002,False,True),
                                     (991600038,True,False)):
            physical=deal(6,Random(seed))
            old_win,old=play(physical,pre_h126_six(),Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
            new_win,new=play(physical,champion_standard(6),
                             Random(seed+10_000_000),cards_per_turn=1,trace=True)
            self.assertEqual((old_win,new_win),(before,after),seed)
            self.assertEqual(old[:3],new[:3])
            self.assertEqual(independent_replay(physical,old)>10,old_win)
            self.assertEqual(independent_replay(physical,new)>10,new_win)
            self.assertTrue(all(tuple(p for p,v in moves)==tuple(range(6))
                                for _t,moves,_after in new))

    def test_five_untouched_independent_rescue_and_regression(self):
        for seed, before, after in ((998500022,False,True),
                                     (998500140,True,False),
                                     (999500106,False,True),
                                     (999500043,True,False)):
            physical=deal(5,Random(seed))
            old_win,old=play(physical,pre_h127_five(),Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
            new_win,new=play(physical,champion_standard(5),
                             Random(seed+10_000_000),cards_per_turn=1,trace=True)
            self.assertEqual((old_win,new_win),(before,after),seed)
            self.assertEqual(old[:4],new[:4])
            self.assertEqual(independent_replay(physical,old)>10,old_win)
            self.assertEqual(independent_replay(physical,new)>10,new_win)
            self.assertTrue(all(tuple(p for p,v in moves)==tuple(range(5))
                                for _t,moves,_after in new))

if __name__=="__main__":
    unittest.main()
