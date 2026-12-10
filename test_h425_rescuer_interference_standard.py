"""H425 adversarial tests for purely postgame physical interference oracle."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from final_round_reservation import independent_replay
from h425_rescuer_interference_standard import (
    independent_tail, independently_advance, inspect, STARTS)
from h421_pivotality_census_standard import tail_win

class H425Tests(unittest.TestCase):
    def test_wrong_card_and_wrong_round(self):
        for n in (4,5,6):
            h=[(9,8),(10,7)]+[(2,2)]*(n-2)
            if n==4:
                h=[(9,8,1),(10,7,1),(2,2),(3,3)]
            good=(9,10,2,3) if n==4 else (9,10)+(2,)*(n-2)
            self.assertEqual(independent_tail(n,9,h,good),
                             tail_win(n,9,h,good))
            with self.assertRaises(ValueError):
                independent_tail(n,9,h,(11,)+good[1:])
            with self.assertRaises(ValueError):
                independent_tail(n,9,h[:-1],good)
    def test_two_round_and_seven_round_boundary(self):
        self.assertEqual(independently_advance(9,(9,10,2,2)),11)
        self.assertEqual(independently_advance(9,(9,9,10,2)),9)
        # FOUR has an extra 2/2/1/1 final geometry, never an eighth.
        h=((9,8,1),(10,7,1),(2,2),(3,3))
        self.assertTrue(independent_tail(4,9,h,(9,10,2,3)))
        self.assertFalse(independent_tail(4,9,h,(8,10,2,3)))
    def test_all_joint_actions_original_deck_small_smoke(self):
        from itertools import product
        from h421_pivotality_census_standard import CUT
        for n in (4,5,6):
            seed=STARTS[n][0]
            o=deal(n,Random(seed))
            won,history=play(o,lambda h,t,p,s,r:min(h),Random(5),trace=True)
            self.assertEqual(independent_replay(o,history)>10,won)
            cut=CUT[n]
            if len(history)>cut:
                hands=[list(h) for h in o]
                for _,moves,_ in history[:cut]:
                    for seat,value in moves:hands[seat].remove(value)
                for first in product(*(sorted(set(h)) for h in hands)):
                    self.assertEqual(independent_tail(n,history[cut-1][2],hands,first),
                                     tail_win(n,history[cut-1][2],hands,first))
    def test_champion_original_smoke(self):
        for n in (4,5,6):
            one=inspect(n,STARTS[n][0])
            self.assertEqual(one["seed"],STARTS[n][0])
            self.assertIn("won",one)
            if not one["won"]:
                self.assertEqual(one["oracle"], one["min_radius"] is not None)
                self.assertTrue(one["rescuers"]==0 or one["min_radius"]==1)

if __name__=="__main__":
    unittest.main()
