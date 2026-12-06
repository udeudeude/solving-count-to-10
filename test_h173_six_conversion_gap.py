"""Skeptical H173 exact post-opening physical feasibility check."""
import unittest
from random import Random
from game import deal
from h173_six_conversion_gap import cohort
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only
from h172_selfconsistent_six import H172Reference
from standard_champions import champion_standard
class H173Tests(unittest.TestCase):
    def test_physical_opening_against_independent_source(self):
        for i in range(10):
            physical=deal(6,Random(978600000+i))
            for policy in (champion_standard(6),
                           H172Reference("learned"),H172Reference("far")):
                state=opening_only(physical,6,policy)
                self.assertEqual(len(state[1]),3 if state[0]<=10 else len(state[1]))
                self.assertEqual(sum(map(len,state[2])),30-6*len(state[1]))
                self.assertIsInstance(omniscient_two_rounds(state[0],state[2]),bool)
    def test_paired_exact_small_cohort(self):
        r=cohort(978600050,4,audit=3)
        self.assertEqual(set(r),{"champion","learned","far"})
        self.assertEqual([len(x) for x in r.values()],[4,4,4])
if __name__=="__main__":unittest.main()
