"""Skeptical H254 checks: independent original engine, no false markers or count drift."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h254_natural_signal_census import audit_round, cohort, COHORTS, empirical_information

class H254Tests(unittest.TestCase):
    def test_independent_h254_all_counts_and_unequal_four_hands(self):
        for n in (4,5,6):
            for seed in (1769600000+n, 1769600200+n, 1769600300+n):
                hands=deal(n,Random(seed))
                w,trace=play(hands,champion_standard(n),Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
                self.assertEqual(bool(independent_replay(hands,trace)>10),w)
                stat=audit_round(hands,trace,w)
                self.assertEqual(stat["H253_marker_false"],stat["H251_marker_false"])
                self.assertEqual(stat["H253_marker_true"]-stat["H251_marker_true"],
                                 stat["new_true_plays"])
                self.assertGreaterEqual(stat["new_true_plays"],0)
    def test_information_independent_of_state_count_scale(self):
        a=Counter({"H251_marker_true":50, "H251_marker_false":0,
                   "H251_silent_true":0, "H251_silent_false":50})
        self.assertAlmostEqual(empirical_information(a,"H251"),1.)
        self.assertAlmostEqual(empirical_information(Counter(),"H251"),0.)
    def test_strict_frozen_seed_guard(self):
        for bad in (3,7,0):
            with self.assertRaises(ValueError):
                cohort(bad,1763600000,2)
        with self.assertRaises(ValueError):
            cohort(6,COHORTS[4][0],2)
        with self.assertRaises(ValueError):
            cohort(4,COHORTS[4][0],251)

if __name__=="__main__":
    unittest.main()
