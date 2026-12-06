"""Skeptical H142 holdout wrapper checks before untouched sample."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h142_independent_five import cohort,exact_two_sided_p
from h141_selfconsistent_five import H141TrueOpeningFive
from standard_champions import champion_standard


class H142Skeptic(unittest.TestCase):
    def test_exact_paired_small_probabilities(self):
        self.assertEqual(exact_two_sided_p(0,0),1.)
        self.assertEqual(exact_two_sided_p(0,1),1.)
        self.assertEqual(exact_two_sided_p(0,8),2/256)
        self.assertEqual(exact_two_sided_p(2,2),1.)
        self.assertGreater(exact_two_sided_p(3,5),0)

    def test_original_source_replay_with_changed_opening(self):
        for i in range(9):
            seed=898900000+i
            physical=deal(5,Random(seed))
            for policy in (champion_standard(5),
                           H141TrueOpeningFive("last",5000,2)):
                won,history=play(physical,policy,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,history)>10,won)
                self.assertEqual(tuple(map(len,physical)),(6,6,6,6,6))
                self.assertTrue(all(
                    tuple(seat for seat,_v in moves)==(0,1,2,3,4)
                    for _t,moves,_a in history))

    def test_invalid_sample_count(self):
        with self.assertRaises(ValueError):
            cohort(899900000,1,audit=0)
        with self.assertRaises(ValueError):
            cohort(899900000,2,audit=3)

if __name__=="__main__":
    unittest.main()
