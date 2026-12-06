"""H147 skeptical argument checks for public cap-only change."""
import unittest
from random import Random

from game import deal,play
from h141_selfconsistent_five import H141TrueOpeningFive,changed_five_plan
from h146_public_world_census_five import public_world_count_five
from h147_cap_witness_five import cohort

class H147Skeptic(unittest.TestCase):
    def test_public_overflow_witness_from_h146(self):
        seed=909500344
        physical=deal(5,Random(seed))
        old,trace=play(physical,H141TrueOpeningFive("last",5000,2),
                       Random(seed+10000000),trace=True,cards_per_turn=1)
        worlds,kind=public_world_count_five(trace[:4])
        self.assertEqual(kind,"5001_10000")
        self.assertGreater(worlds,5000)
        self.assertLessEqual(worlds,10000)
        tables,mass,info=changed_five_plan(trace[:4],"last",10000,2)
        self.assertTrue(tables)
        self.assertTrue(0<=info[1]<=info[2]<=mass)

    def test_invalid_sample(self):
        with self.assertRaises(ValueError):
            cohort(909500000,1)

if __name__=="__main__":
    unittest.main()
