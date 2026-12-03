"""Legal information boundary, policy equivalence, and joint value audits."""
import unittest
from random import Random

from game import deal,play
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from third_six import ThirdSix
from joint_three_six import JointThreeSix, public_three_plan
from joint_six import JointSix,public_team_plan
from public_role_oracle import public_nominations
from dynamic_role_team_six import DynamicRoleSix


class DynamicRoleSixTests(unittest.TestCase):
    def test_fixed_mode_preserves_original_exact_policies(self):
        for seed in range(94090000,94090008):
            hands=deal(6,Random(seed))
            for old,new in ((JointSix(),DynamicRoleSix("fixed",2)),
                            (JointThreeSix(),DynamicRoleSix("fixed",3))):
                a,h1=play(hands,old,trace=True)
                b,h2=play(hands,new,trace=True)
                self.assertEqual((a,h1),(b,h2))
            history=h1[:3]
            self.assertEqual(public_team_plan(history),
                             public_team_plan(history,"fixed"))
            self.assertEqual(public_three_plan(history),
                             public_three_plan(history,"fixed"))

    def test_public_conditional_exact_value_monotonicity(self):
        for seed in range(94090100,94090108):
            hands=deal(6,Random(seed))
            _,trace=play(hands,BookSix(),trace=True)
            if len(trace)<3:
                continue
            history=trace[:3]
            for mode in ("reverse","productive","collided"):
                selected=public_nominations(6,history,mode)
                team2,_,d2=public_team_plan(history,mode)
                team3,_,d3=public_three_plan(history,mode)
                self.assertEqual(team2,selected[:2])
                self.assertEqual(team3,selected[:3])
                if d2[3]:
                    self.assertEqual(d2[3],d3[3])
                    self.assertLessEqual(d2[0],d2[2])
                    self.assertLessEqual(d2[2],d3[1])
                    self.assertLessEqual(d3[1],d3[2])

    def test_independent_one_card_public_replay(self):
        for mode in ("reverse","productive","collided"):
            for seed in range(94090200,94090205):
                hands=deal(6,Random(seed))
                success,hist=play(hands,DynamicRoleSix(mode,3),
                                  trace=True,cards_per_turn=1)
                self.assertEqual(success,independent_replay(hands,hist)>10)
                self.assertTrue(all(len(moves)==6 for _,moves,_ in hist))


if __name__=="__main__":
    unittest.main()
