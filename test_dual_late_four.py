"""A skeptical full-hand and local-score audit for two FOUR late seats."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from dual_late_four import DualLateFour
from late_four_specialist import LateFourSpecialist,score_late_four,reference_four
from test_late_four_specialist import episode, independent_ordered_worlds

class DualFourTests(unittest.TestCase):
    def test_both_orders_physical_engine(self):
        ref=reference_four()
        for seed in range(448400000,448400025):
            state=episode(seed)
            if state is None:continue
            hands,h,rem=state
            for first in (0,1):
                won,trace=play(hands,DualLateFour(ref,first),
                               Random(seed+10_000_000),trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,trace)>10)
                self.assertEqual(trace[:6],h)
                self.assertTrue(all(len(moves)==4 for _,moves,_ in trace[:7]))

    def test_second_seat_exact_best_response(self):
        ref=reference_four()
        confirmed=0
        for seed in range(448400000,448400030):
            state=episode(seed)
            if state is None:continue
            _,h,rem=state
            for first in (0,1):
                second=1-first
                hand=tuple(rem[second]);t=h[-1][2]
                primary=LateFourSpecialist(ref,first)
                old=primary(hand,t,h,second,Random(0))
                new=DualLateFour(ref,first)(hand,t,h,second,Random(0))
                a,b,n=score_late_four(primary,hand,h,second)
                self.assertGreater(n,0)
                self.assertIn(new,hand)
                if hand[0]!=hand[1]:
                    value={hand[0]:a,hand[1]:b}
                    self.assertGreaterEqual(value[new],value[old])
            confirmed+=1
            if confirmed>=5:break
        self.assertGreater(confirmed,0)

if __name__=="__main__":
    unittest.main()
