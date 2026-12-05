"""Skeptical exact third-step physical and expectation checks."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from triple_late_four import TripleLateFour
from dual_late_four import DualLateFour
from late_four_specialist import score_late_four,reference_four
from test_late_four_specialist import episode,independent_ordered_worlds

class TripleFourTests(unittest.TestCase):
    def test_two_orders_and_full_physical_replay(self):
        base=reference_four()
        checked=0
        for seed in range(448400000,448400045):
            ep=episode(seed)
            if ep is None:continue
            hands,h,rem=ep
            for seat in (0,1):
                old,oh=play(hands,DualLateFour(base,seat),
                            Random(seed+10_000_000),trace=True,cards_per_turn=1)
                new,nh=play(hands,TripleLateFour(base,seat),
                            Random(seed+10_000_000),trace=True,cards_per_turn=1)
                self.assertEqual(nh[:6],oh[:6])
                self.assertEqual(new,independent_replay(hands,nh)>10)
                self.assertTrue(all(len(moves)==4 for _,moves,_ in nh[:7]))
            checked+=1
            if checked>=4:break
        self.assertGreater(checked,0)

    def test_third_step_labeled_world_scores_and_best_response(self):
        base=reference_four()
        checked=0
        for seed in range(448400000,448400050):
            ep=episode(seed)
            if ep is None:continue
            _,hist,remaining=ep
            for seat in (0,1):
                hand=tuple(remaining[seat])
                prior=DualLateFour(base,seat)
                target=hist[-1][2]
                old=prior(hand,target,hist,seat,Random(0))
                new=TripleLateFour(base,seat)(hand,target,hist,seat,Random(0))
                a,b,total=score_late_four(prior,hand,hist,seat)
                literal=independent_ordered_worlds(prior,hand,hist,seat)
                self.assertEqual((a,b,total),literal)
                if hand[0]!=hand[1]:
                    value=dict(zip(hand,(a,b)))
                    self.assertGreaterEqual(value[new],value[old])
            checked+=1
            if checked>=4:break
        self.assertGreater(checked,0)

if __name__=="__main__":
    unittest.main()
