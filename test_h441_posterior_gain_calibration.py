"""Skeptical H441 pure-public-prefix and exact payoff calibration."""
import unittest
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h441_posterior_gain_calibration import original_public_prefix, score_public_prefix


class H441Tests(unittest.TestCase):
    def test_public_prefix_identical_to_champion(self):
        for seed in (20406569990,20406569991,20406569992):
            hands=deal(6,Random(seed))
            prefix,early=original_public_prefix(hands,seed)
            won,hist=play(hands,champion_standard(6),
                          Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(prefix,hist[:len(prefix)])
            self.assertEqual(early,len(hist)<=3 and won)

    def test_nonnegative_mass_and_real_conditional_probability(self):
        for seed in (20406569990,20406569991,20406569992):
            prefix,early=original_public_prefix(deal(6,Random(seed)),seed)
            stats=score_public_prefix(prefix)
            self.assertGreaterEqual(stats["delta_mass"],0)
            self.assertGreaterEqual(stats["delta_prob"],0.)
            self.assertLessEqual(stats["delta_prob"],1.)
            if stats["eligible"]:
                self.assertGreater(stats["mass"],0)
                self.assertEqual(stats["new_score"]-stats["old_score"],stats["delta_mass"])
                self.assertAlmostEqual(stats["delta_prob"],stats["delta_mass"]/stats["mass"])


if __name__=="__main__":
    unittest.main()
