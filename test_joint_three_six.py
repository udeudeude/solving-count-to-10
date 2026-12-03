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


    def test_after_third_exactly_matches_independent_private_posteriors(self):
        """The three-seat tensor reproduces ThirdSix, not an approximate proxy."""
        from collections import Counter
        from math import comb
        from third_six import third_scores
        verified=0
        for _,_,history in self.histories():
            seats,plan,diagnostics=public_three_plan(history)
            if not plan:
                continue
            target=history[-1][2]
            played=Counter(v for _,moves,_ in history for _,v in moves)
            left=Counter({v:3-played[v] for v in range(1,11)})
            improvement=0
            for pair in plan[seats[2]]:
                if pair[0]==pair[1]:
                    # There is no alternate play for a duplicate-only pair.
                    continue
                x,y=pair
                ways=left[x]*left[y]
                w0,w1,mass=third_scores(pair,target,history,seats[2])
                self.assertGreater(mass,0)
                base=BookSix()(pair,target,history,seats[2],Random(0))
                old_score=w0 if base==pair[0] else w1
                improvement+=ways*(max(w0,w1)-old_score)
            self.assertEqual(improvement,diagnostics[1]-diagnostics[0])
            verified+=1
            if verified==2:
                break
        self.assertEqual(verified,2)


    def test_exact_improvement_witness_and_pointwise_regression(self):
        """Positive conditional team payoff need not win every actual deal."""
        seed=89800010
        hands=deal(6,Random(seed))
        _,trace=play(hands,BookSix(),trace=True,cards_per_turn=1)
        _,_,diag=public_three_plan(trace[:3])
        self.assertEqual((diag[2]-diag[1],diag[3]),(408,9147))
        self.assertGreater(diag[2],diag[1])

        for seed,expected in ((89800029,(False,True)),
                              (89800106,(True,False))):
            hands=deal(6,Random(seed))
            actual=(play(hands,ThirdSix(),cards_per_turn=1),
                    play(hands,JointThreeSix(),cards_per_turn=1))
            self.assertEqual(actual,expected)


if __name__=="__main__":
    unittest.main()
