"""Skeptical conditional-posterior and private-information boundary tests."""
import unittest
from random import Random
from best_fourth_six import public_best_fourth
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from game import deal, play
from joint_three_six import public_three_plan
from public_meta_team_six import best_public_nomination
from opening_aware_meta_fourth_six import OpeningAwareMetaFourthSix, REBALANCED
from rebalanced_six import RebalancedSix
from plurality_rescue import PluralityRescue
from fourth_five import FourthFive

class OpeningAwareMetaTests(unittest.TestCase):
    def test_opening_aware_public_mass_and_noninferiority(self):
        found = 0
        for seed in range(101690000,101690100):
            hands=deal(6,Random(seed))
            _,trace=play(hands,REBALANCED,trace=True,cards_per_turn=1)
            if len(trace)<4:continue
            h=trace[:3]
            mode,team,plans,d3=best_public_nomination(h,base=REBALANCED)
            seat,extra,d4=public_best_fourth(h,REBALANCED)
            if not d3[1]:continue
            self.assertEqual(d3[1],d4[2])
            self.assertGreaterEqual(d3[0],d3[2])
            self.assertGreaterEqual(d4[0],d3[0])
            self.assertGreaterEqual(d4[0],d4[1])
            self.assertNotIn(seat,team)
            for p,mapping in {**plans,seat:extra}.items():
                self.assertTrue(all(action in pair for pair,action in mapping.items()))
            found+=1
            if found==2:break
        self.assertEqual(found,2)

    def test_original_public_scores_still_exactly_identical(self):
        for seed in range(101691000,101691040):
            hands=deal(6,Random(seed))
            _,trace=play(hands,BookSix(),trace=True,cards_per_turn=1)
            if len(trace)<4:continue
            h=trace[:3]
            self.assertEqual(best_public_nomination(h),
                             best_public_nomination(h,base=BookSix()))
            self.assertEqual(public_best_fourth(h),
                             public_best_fourth(h,BookSix()))
            self.assertEqual(public_three_plan(h),
                             public_three_plan(h,base=BookSix()))
            return
        self.fail("no live BookSix state")

    def test_replay_unchanged_opening_and_duplicate_hands(self):
        for seed in range(101692000,101692006):
            hands=deal(6,Random(seed))
            traces=[]
            for policy in (REBALANCED, OpeningAwareMetaFourthSix(add_fourth=False),
                           OpeningAwareMetaFourthSix()):
                won,h=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,h)>10)
                self.assertTrue(all(len(plays)==6 for _,plays,_ in h))
                traces.append(h)
            self.assertEqual(traces[0][:3],traces[1][:3])
            self.assertEqual(traces[1][:3],traces[2][:3])

    def test_other_standard_player_counts_unequal_hands(self):
        for players,policy in ((4,PluralityRescue()),(5,FourthFive())):
            for seed in range(101693000,101693003):
                hands=deal(players,Random(seed))
                won,h=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,h)>10,won)
                for _,moves,_ in h:
                    self.assertEqual(len({p for p,_ in moves}),len(moves))
                    self.assertLessEqual(len(moves),players)

if __name__=="__main__":
    unittest.main()
