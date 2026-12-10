"""H421 adversarial boundary and physical geometry tests."""
import unittest
from random import Random
from h421_pivotality_census_standard import (
    H421Pull, advance, four_sixth_win, tail_win, compare, CUT)

class H421Tests(unittest.TestCase):
    def test_four_real_sixth_and_seventh(self):
        hands=((9,8,1),(10,7,1),(2,2),(3,3))
        self.assertFalse(four_sixth_win(9,hands,(8,10,2,3)))
        self.assertTrue(four_sixth_win(9,hands,(9,10,2,3)))
        with self.assertRaises(ValueError):
            four_sixth_win(9,((9,8),(10,7),(2,2),(3,3)),(9,10,2,3))
    def test_five_six_one_seat_oracle(self):
        for n in (5,6):
            hands=[(9,8),(10,7)]+[(2,2)]*(n-2)
            self.assertFalse(tail_win(n,9,hands,(8,10)+(2,)*(n-2)))
            self.assertTrue(tail_win(n,9,hands,(9,10)+(2,)*(n-2)))
    def test_singleton_not_necessarily_complete(self):
        self.assertEqual(advance(9,(9,2,2,3)),10)
        self.assertEqual(advance(9,(9,10,2,3)),11)
    def test_private_pull_only_own_and_public(self):
        for n in (4,5,6):
            strategy=H421Pull(n,lambda h,t,p,s,r:8)
            history=tuple((3,tuple((s,3 if s==0 and j<2 else 5)
                                  for s in range(n)),3)
                           for j in range(CUT[n]))
            self.assertEqual(strategy((3,8),3,history,0,Random(1)),3)
            self.assertTrue(strategy.own_deviation[0])
            self.assertEqual(strategy((3,8),4,history,0,Random(1)),8)
            self.assertEqual(strategy((3,8),3,history[:-1],0,Random(1)),8)
    def test_four_private_deviator_final_fallback(self):
        strategy=H421Pull(4,lambda h,t,p,s,r:8)
        strategy.own_deviation[0]=True
        self.assertEqual(strategy((4,10),4,tuple([None]*6),0,Random(1)),4)
    def test_paired_exact(self):
        self.assertEqual(compare([1,0,1],[1,0,1])["exact_two_sided_p"],1.)
        self.assertAlmostEqual(compare([1]*6,[0]*6)["exact_two_sided_p"],.03125)
    def test_real_original_smoke_all_counts(self):
        from game import deal,play
        from final_round_reservation import independent_replay
        for n in (4,5,6):
            original=deal(n,Random(20405900000+n))
            won,trace=play(original,H421Pull(n),Random(6),trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(original,trace)>10),won)
            self.assertTrue(won or len(trace)=={4:7,5:6,6:5}[n])

if __name__=="__main__":
    unittest.main()
