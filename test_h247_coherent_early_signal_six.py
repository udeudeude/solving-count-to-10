"""Skeptical H247 policy-conditioned original-card posterior and one-card tests."""
import unittest
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h245_one_round_channel import remaining_after
from h247_coherent_early_signal_six import (
    H247Opening,H247CoherentSix,cohort,STARTS,paired_exact_p,
)
from standard_champions import champion_standard


class H247Tests(unittest.TestCase):
    def test_first_round_unchanged_and_all_early_plays_physically_legal(self):
        for k in range(5):
            seed=1747600000+k
            hands=deal(6,Random(seed))
            base_won,base=play(hands,champion_standard(6),Random(seed+10000000),
                               trace=True,cards_per_turn=1)
            changed_won,changed=play(hands,H247Opening(),Random(seed+10000000),
                                     trace=True,cards_per_turn=1)
            self.assertEqual(base[0],changed[0])
            self.assertEqual(independent_replay(hands,changed)>10,changed_won)
            if len(changed)>=3:
                before=tuple(changed[:3])
                current=remaining_after(hands,before)
                for seat,own in enumerate(current):
                    self.assertEqual(len(own),2)
                    self.assertTrue(prior_play_compatible(
                        H247Opening(),tuple(own),before,seat))
            for r,(_t,row,_a) in enumerate(changed):
                self.assertEqual(tuple(seat for seat,_v in row),tuple(range(6)))

    def test_paired_probability_and_frozen_seeds(self):
        self.assertEqual(paired_exact_p(0,0),1.0)
        self.assertEqual(paired_exact_p(2,0),0.5)
        self.assertEqual(paired_exact_p(7,0),0.015625)
        self.assertEqual(paired_exact_p(1,1),1.0)
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+7,2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],201)

    def test_two_complete_coherent_original_six_games(self):
        result=cohort(STARTS[0],2)
        self.assertEqual(result["games"],2)
        self.assertEqual(result["counts"]["games"],2)
        self.assertIn("H196_actual_wins",result["counts"])
        self.assertIn("H247_actual_wins",result["counts"])


if __name__=="__main__":
    unittest.main()
