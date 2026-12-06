"""Independent skeptical original-source and fixed-opening cap invariants."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h141_selfconsistent_five import H141TrueOpeningFive,changed_five_plan
from h145_world_cap_five import CAPS,cohort
from standard_champions import champion_standard,pre_h141_five
from h124_correct_five import CorrectedChampionFive

class H145Skeptic(unittest.TestCase):
    def test_frozen_champion_and_previous_control(self):
        self.assertEqual(champion_standard(5),H141TrueOpeningFive("last",5000,2))
        self.assertEqual(pre_h141_five(),CorrectedChampionFive(2))
        self.assertEqual(CAPS,{"low":1000,"champion":5000,"extended":10000})

    def test_private_support_and_cap_boundary(self):
        for i in range(7):
            seed=906400000+i
            physical=deal(5,Random(seed))
            histories={}
            for cap in (1000,5000,10000):
                win,trace=play(physical,H141TrueOpeningFive("last",cap,2),
                               Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,trace)>10,win)
                self.assertEqual(tuple(map(len,physical)),(6,6,6,6,6))
                histories[cap]=trace
            self.assertEqual(histories[1000][:4],histories[5000][:4])
            self.assertEqual(histories[5000][:4],histories[10000][:4])
            prefix=histories[5000][:4]
            if len(prefix)==4 and prefix[-1][2]<=10:
                t5,m5,inf5=changed_five_plan(prefix,"last",5000,2)
                t10,m10,inf10=changed_five_plan(prefix,"last",10000,2)
                self.assertEqual(inf5[0],inf10[0])
                if inf10[0]<=5000:
                    self.assertEqual(t5,t10)
                elif inf10[0]<=10000:
                    self.assertFalse(t5)
                    self.assertTrue(t10)
                    self.assertLessEqual(inf10[1],inf10[2])
                else:
                    self.assertFalse(t10)

    def test_invalid_cohorts(self):
        with self.assertRaises(ValueError):
            cohort(906400000,1)
        with self.assertRaises(ValueError):
            cohort(906400000,2,3)

if __name__=="__main__":
    unittest.main()
