"""H430 private/public access boundary and original physical engine tests."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h430_public_nominee_yield_standard import H430Yield,nominated_seat,CUT,ROUNDS

class H430Tests(unittest.TestCase):
    def test_public_nominee_determinism(self):
        for n in (4,5,6):
            h=tuple((1,tuple((s,9 if s==0 and j==0 else 3)
                                 for s in range(n)),1)
                    for j in range(CUT[n]))
            a=nominated_seat(n,9,h)
            self.assertEqual(a,nominated_seat(n,9,h))
            self.assertTrue(0<=a<n)
            p=H430Yield(n,lambda h,t,p,s,r:9)
            self.assertEqual(p((9,8),9,h,a,Random(1)),8)
            self.assertTrue(a in p.own_deviation)
            for s in range(n):
                if s!=a:
                    self.assertEqual(p((9,8),9,h,s,Random(1)),9)
                    self.assertTrue(s not in p.own_deviation)
    def test_necessity_of_public_one_spent_and_private_single_copy(self):
        for n in (4,5,6):
            h=tuple((1,tuple((s,9 if s==0 and j<2 else 3)
                                 for s in range(n)),1)
                    for j in range(CUT[n]))
            p=H430Yield(n,lambda hand,t,history,s,rng:9)
            s=nominated_seat(n,9,h)
            self.assertEqual(p((9,8),9,h,s,Random(1)),9)
            only_one=tuple((1,tuple((seat,9 if seat==0 and j==0 else 3)
                                    for seat in range(n)),1)
                           for j in range(CUT[n]))
            self.assertEqual(p((9,9,8),9,only_one,nominated_seat(n,9,only_one),Random(1)),9)
    def test_four_private_final_fallback(self):
        p=H430Yield(4,lambda h,t,history,s,r:9)
        p.own_deviation.add(0)
        self.assertEqual(p((3,10),8,tuple([None]*6),0,Random(1)),3)
    def test_actual_original_game_smoke(self):
        for n in (4,5,6):
            h=deal(n,Random(20406200000+n))
            outcome,trace=play(h,H430Yield(n),Random(7),trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(h,trace)>10),outcome)
            self.assertTrue(outcome or len(trace)==ROUNDS[n])

if __name__=="__main__":
    unittest.main()
