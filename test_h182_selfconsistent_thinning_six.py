"""H182 skeptical: no opponent-private leak, actual original physical games."""
import unittest
from random import Random

from game import deal
from h150_fanout_prefix_ceiling import opening_only
from h181_champion_anchored_thinning_standard import ChampionAnchoredThinning
from h182_selfconsistent_thinning_six import H182CorrectedSix, cohort
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six


class H182Tests(unittest.TestCase):
    def test_whole_policy_posterior_contains_actual_pairs(self):
        opening = ChampionAnchoredThinning(6, "thin20_spare")
        good = 0
        for seed in range(997100000, 997100024):
            physical = deal(6, Random(seed))
            target, prefix, residual = opening_only(physical, 6, opening)
            if len(prefix) < 3 or target > 10:
                continue
            for seat, hand in enumerate(residual):
                self.assertTrue(prior_play_compatible(
                    opening, tuple(sorted(hand)), prefix, seat))
            tables, mass, info = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h181_thin20_spare", "initial")
            if tables:
                good += 1
                self.assertGreater(mass, 0)
                self.assertGreaterEqual(info[2], info[1])
                for seat, hand in enumerate(residual):
                    self.assertIn(tuple(sorted(hand)), tables[seat])
            if good >= 2:
                break
        self.assertGreater(good, 0, "no completed supported original deal")

    def test_precommitted_fixed_limits(self):
        with self.assertRaises(ValueError):
            H182CorrectedSix(1234,2)
        with self.assertRaises(ValueError):
            H182CorrectedSix(10000,4)

    def test_full_original_game_audit(self):
        wins, ceilings = cohort(997200000, 2, audit=2)
        for name in wins:
            self.assertEqual(len(wins[name]),2)
            self.assertLessEqual(sum(wins[name]),sum(ceilings[name]))


if __name__ == "__main__":
    unittest.main()
