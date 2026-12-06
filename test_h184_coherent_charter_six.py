"""Skeptical tests: H184 true-physical posterior, public knowledge only."""
import unittest
from random import Random
from game import deal
from h183_role_charter_standard import RoleCharter
from h150_fanout_prefix_ceiling import opening_only
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from h184_coherent_charter_six import H184CoherentCharterSix,cohort


class H184Tests(unittest.TestCase):
    def test_posterior_admits_true_private_pairs(self):
        base=RoleCharter(6,"rotating_certificate")
        eligible=0
        for seed in range(1001300000,1001300050):
            physical=deal(6,Random(seed))
            target,prefix,left=opening_only(physical,6,base)
            if len(prefix)<3 or target>10:
                continue
            for p,hand in enumerate(left):
                self.assertTrue(prior_play_compatible(base,tuple(sorted(hand)),prefix,p))
            tables,mass,info=exact_public_team_plan_six(
                prefix,10000,2,"forward","h183_rotating_certificate","initial")
            if tables:
                eligible+=1
                self.assertGreater(mass,0)
                self.assertGreaterEqual(info[2],info[1])
                for p,hand in enumerate(left):
                    self.assertIn(tuple(sorted(hand)),tables[p])
            if eligible>=2:
                break
        self.assertGreater(eligible,0)

    def test_fixed_complexity_and_original_game(self):
        with self.assertRaises(ValueError):
            H184CoherentCharterSix(123)
        with self.assertRaises(ValueError):
            H184CoherentCharterSix(10000,3)
        a,b=cohort(1001400000,2,audit=2)
        for key in a:
            self.assertEqual(len(a[key]),2)
            self.assertLessEqual(sum(a[key]),sum(b[key]))


if __name__=='__main__': unittest.main()
