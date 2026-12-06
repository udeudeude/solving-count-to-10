"""H177 independent sanity checks for silent-public-policy posterior attribution."""
import unittest
from random import Random

from game import deal
from h176_selective_six import H176Opening
from standard_champions import pre_h126_six
from h177_silent_posterior_six import cohort


class H177Tests(unittest.TestCase):
    def test_no_opponent_hands_are_consulted_by_gate(self):
        gate = H176Opening()
        for k in range(120):
            physical = deal(6, Random(987100000+k))
            own = physical[0]
            old = pre_h126_six()(tuple(own),1,(),0,Random(0))
            new = gate(tuple(own),1,(),0,Random(0))
            self.assertIn(new,own)
            for other in range(1,6):
                self.assertEqual(gate(tuple(physical[other]),1,(),other,Random(0)),
                                 pre_h126_six()(tuple(physical[other]),1,(),other,Random(0)))
            self.assertEqual(new,gate(tuple(reversed(own)),1,(),0,Random(0)))
            if old != new:
                self.assertNotEqual(old,new)

    def test_actual_source_replay_and_exhaustive_group_assignment(self):
        records = cohort(987200000, 3, audit=3)
        self.assertEqual(sum(row["n"] for row in records.values()),3)
        for row in records.values():
            self.assertEqual(row["selective_win"]-row["champion_win"],
                             row["rescues"]-row["regressions"])
            self.assertLessEqual(row["selective_win"],row["selective_feasible"])
            self.assertLessEqual(row["champion_win"],row["champion_feasible"])


if __name__ == "__main__":
    unittest.main()
