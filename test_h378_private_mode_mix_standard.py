import unittest
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h373_private_safe_filler_standard import CUT,ROUNDS
from h376_public_attribution_terminal import H376Strategy
from h378_private_mode_mix_standard import H378Strategy,MODES,BASES,cohort,local_chart,paired

class H378Skeptic(unittest.TestCase):
    def test_private_public_charts(self):
        for n in (4,5,6):
            for seat in range(n):
                hand=(1,2,2,7,9)
                for mode in MODES:
                    chart=local_chart(n,mode,hand,2,(),seat)
                    self.assertIn(chart,("cyclic","avoid_seen","favor_seen"))
                    x=H378Strategy(n,mode)(hand,2,(),seat,Random(0))
                    self.assertIn(x,hand)
                    self.assertEqual(x,H378Strategy(n,mode)(hand,2,(),seat,Random(99)))
        self.assertEqual(local_chart(6,"duplicate_future_favor",(3,7,7),
                                     3,(),0),"favor_seen")

    def test_original_rules_and_same_opening(self):
        for n in (4,5,6):
            for i in range(3):
                physical=deal(n,Random(BASES[n]+901+i))
                self.assertEqual(Counter(v for h in physical for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                old,base=play(physical,H376Strategy(n,"cyclic"),trace=True)
                for mode in MODES:
                    won,hist=play(physical,H378Strategy(n,mode),trace=True)
                    self.assertEqual(hist[:CUT[n]],base[:CUT[n]])
                    self.assertEqual(independent_replay(physical,hist)>10,won)
                    self.assertLessEqual(len(hist),ROUNDS[n])
                    if mode=="cyclic":
                        self.assertEqual((won,hist),(old,base))

    def test_small_cohort_and_pair(self):
        self.assertEqual(paired([1,0],[0,1])["exact_p_two_sided"],1.)
        with self.assertRaises(ValueError):
            cohort(3,0,2,2)
        for n in (4,5,6):
            output=cohort(n,0,2,2)
            self.assertEqual(output["count"],2)
            self.assertTrue(output["all_physical_replays"])
            self.assertEqual(set(output["modes"]),set(MODES))
if __name__=="__main__":
    unittest.main()
