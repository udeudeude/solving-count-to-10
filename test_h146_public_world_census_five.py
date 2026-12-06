"""H146 independent public-support counting against H141 source planner."""
import unittest
from random import Random

from game import deal,play
from h139_coherent_collision_standard import CoherentCollisionStandard
from h141_selfconsistent_five import changed_five_plan
from h146_public_world_census_five import public_world_count_five,cohort

class H146Skeptic(unittest.TestCase):
    def test_exact_posterior_world_counts_agree(self):
        for i in range(15):
            seed=908400000+i
            physical=deal(5,Random(seed))
            _won,trace=play(physical,CoherentCollisionStandard(5,"last"),
                            Random(seed+10000000),trace=True,cards_per_turn=1)
            if len(trace)<4:continue
            prefix=trace[:4]
            independent,reason=public_world_count_five(prefix)
            original=changed_five_plan(prefix,"last",1000,2)[2][0]
            self.assertEqual(independent,original,(seed,reason))
            self.assertIn(reason,("success","publicly_impossible","1_1000",
                                  "1001_5000","5001_10000","gt10000"))
    def test_reject_short_and_unattributed_history(self):
        with self.assertRaises(ValueError):
            public_world_count_five(())
        with self.assertRaises(ValueError):
            public_world_count_five(tuple((1,((0,1),),2) for _ in range(4)))
    def test_invalid_sample(self):
        with self.assertRaises(ValueError):
            cohort(908400000,1)
if __name__=="__main__":
    unittest.main()
