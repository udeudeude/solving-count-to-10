"""H384 exact original-deck posterior compatibility and forced scheduling."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h384_early_slot_coherent_four import (
    H384Opening,H384CoherentFour,h384_plan,residual)


class H384Tests(unittest.TestCase):
    def test_legal_full_seven_rounds_and_private_compatibility(self):
        for seed in (20402400000,20402400001):
            original=deal(4,Random(seed))
            a,h=play(original,H384CoherentFour(),
                     Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(original,h)>10),a)
            self.assertTrue(a or len(h)==7)
            self.assertTrue(all(tuple(s for s,_v in moves)==(0,1,2,3)
                                for _t,moves,_u in h))
            if len(h)>=6 and h[5][2]<=10:
                r=residual(original,h[:6])
                tables,info=h384_plan(h[:6])
                self.assertGreater(info[0],0)
                for s in (0,1):
                    self.assertIn(r[s],tables[s])

    def test_new_opening_keeps_initial_five_public_actions(self):
        for seed in (20402400011,20402400017):
            physical=deal(4,Random(seed))
            _,a=play(physical,H384Opening(),
                     Random(seed+10000000),trace=True,cards_per_turn=1)
            from h262_public_ten_mutex import H262Opening
            _,b=play(physical,H262Opening(),
                     Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(a[:5],b[:5])

    def test_wrong_shape_rejected(self):
        with self.assertRaises(ValueError):
            h384_plan(())
        with self.assertRaises(ValueError):
            H384CoherentFour("not_registered")

if __name__=="__main__":
    unittest.main()
