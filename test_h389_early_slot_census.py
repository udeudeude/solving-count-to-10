"""H389 gates and exact early physical reproduction for FIVE/SIX."""
import unittest
from random import Random
from game import deal,play
from h389_early_slot_census import CUT,ROUNDS,STARTS,GAMES,opening,cohort
from standard_champions import champion_standard

class EarlySlotTests(unittest.TestCase):
    def test_registered_original_seeds(self):
        self.assertEqual(STARTS[5],(20402700000,20402720000))
        self.assertEqual(STARTS[6],(20402800000,20402820000))
        self.assertEqual(GAMES,10000)
        for n in (5,6):
            self.assertEqual(ROUNDS[n]-CUT[n],3)
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0]+1,2,0)
    def test_reproduce_live_champion_opening_both_counts(self):
        for n in (5,6):
            for i in range(3):
                seed=STARTS[n][0]+i
                dealt=deal(n,Random(seed))
                original=champion_standard(n)
                early,remaining,target,_rng=opening(dealt,original,n,CUT[n],seed)
                _win,full=play(dealt,original,Random(seed+10000000),cards_per_turn=1,trace=True)
                self.assertEqual(full[:len(early)],early)
                self.assertTrue(target>=1)
if __name__=="__main__":
    unittest.main()
