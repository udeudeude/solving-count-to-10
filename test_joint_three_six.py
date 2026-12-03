"""Independent skeptical tests of six-player three-seat public planning."""
import unittest
from random import Random

from evolved_codebook import BookSix
from game import deal, play
from joint_six import public_team_plan
from joint_three_six import JointThreeSix, public_three_plan
from third_six import ThirdSix, third_seat
from final_round_reservation import independent_replay


class JointThreeTests(unittest.TestCase):
    def histories(self):
        for seed in range(89800000,89800020):
            hands=deal(6,Random(seed))
            win,hist=play(hands,BookSix(),trace=True,cards_per_turn=1)
            self.assertEqual(win,independent_replay(hands,hist)>10)
            if len(hist)>3:
                yield seed,hands,hist[:3]

    def test_exact_posterior_and_conditional_expected_monotonicity(self):
        examined=0
        for seed,_,history in self.histories():
            seats,plan,diag=public_three_plan(history)
            old_seats,old,old_diag=public_team_plan(history)
            self.assertEqual(seats[:2],old_seats)
            self.assertEqual(seats[2],third_seat(history[-1][2]))
            if not old:
                self.assertEqual(plan,{})
                continue
            initial,after_third,final,mass,worlds,changes=diag
            self.assertEqual(initial,old_diag[2])
            self.assertEqual(mass,old_diag[3])
            self.assertGreater(worlds,0)
            self.assertGreaterEqual(after_third,initial)
            self.assertGreaterEqual(final,after_third)
            self.assertEqual(set(plan),set(seats))
            for p,mapping in plan.items():
                for pair,choice in mapping.items():
                    self.assertIn(choice,pair)
            examined+=1
        self.assertGreater(examined,0)

    def test_actual_game_legal_and_public_history_only(self):
        current,challenger=ThirdSix(),JointThreeSix()
        for seed in range(89800000,89800008):
            hands=deal(6,Random(seed))
            w0,h0=play(hands,current,trace=True,cards_per_turn=1)
            w1,h1=play(hands,challenger,trace=True,cards_per_turn=1)
            self.assertEqual(h0[:3],h1[:3])
            self.assertEqual(w0,independent_replay(hands,h0)>10)
            self.assertEqual(w1,independent_replay(hands,h1)>10)
            for _,moves,_ in h1:
                self.assertEqual(len(moves),6)
                self.assertEqual(set(p for p,_ in moves),set(range(6)))
            if len(h1)>3:
                seats,plan,_=public_three_plan(h1[:3])
                for p in seats:
                    fourth=dict(h1[3][1])[p]
                    first_three=[v for _,moves,_ in h1[:3] for seat,v in moves if seat==p]
                    left=list(hands[p])
                    for v in first_three:
                        left.remove(v)
                    self.assertEqual(fourth,plan.get(p,{}).get(
                        tuple(sorted(left)),
                        BookSix()(tuple(left),h1[3][0],h1[:3],p,Random(0))))


if __name__=="__main__":
    unittest.main()
