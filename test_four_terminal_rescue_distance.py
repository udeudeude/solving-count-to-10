"""Skeptical 8/8/7/7 FOUR rescue-distance tests with duplicate copy handling."""
import unittest
from random import Random
from game import deal,play
from dual_late_four import DualLateFour
from late_four_specialist import reference_four
from late_four_oracle_gap import terminal_world,omniscient_terminal_possible
from four_terminal_rescue_distance import four_distance
from final_round_reservation import advance, independent_replay


class FourRescueDistanceTests(unittest.TestCase):
    def test_unequal_hands_and_full_source_game(self):
        policy=DualLateFour(reference_four(),1)
        checked=0
        for seed in range(500400000,500400100):
            initial=deal(4,Random(seed))
            won,h=play(initial,policy,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(initial,h)>10),won)
            if len(h)<=6:continue
            rem,target=terminal_world(initial,h[:6])
            self.assertEqual(list(map(len,rem)),[2,2,1,1])
            actual=[v for _,v in h[6][1]]
            d,best=four_distance(initial,h[:6],actual)
            expected=omniscient_terminal_possible(initial,h[:6])
            if not expected:
                self.assertIsNone(d)
            else:
                brute=min(sum(rem[p][i]!=actual[p] for p,i in ((0,b0),(1,b1)))
                          for b0,b1 in expected)
                self.assertEqual(d,brute)
                if won:self.assertEqual(d,0)
                self.assertTrue(all(len(s)==d for s in best))
            checked+=1
            if checked>=12: break
        self.assertEqual(checked,12)

    def test_invalid_actual_plays_rejected(self):
        initial=deal(4,Random(500400000))
        _,h=play(initial,DualLateFour(reference_four(),1),trace=True)
        if len(h)>=7:
            with self.assertRaises(ValueError):
                four_distance(initial,h[:6],(11,11,11,11))
            with self.assertRaises(ValueError):
                four_distance(initial,h[:6],(1,2))


if __name__=="__main__":
    unittest.main()
