"""Skeptical tests: H187 true-physical posterior, public knowledge only."""
import unittest
from random import Random
from game import deal
from h186_count_certificate_standard import CountCertificateCharter
from h150_fanout_prefix_ceiling import opening_only
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from h187_coherent_charter_six import H187CoherentCountSix,cohort


class H187Tests(unittest.TestCase):
    def test_posterior_admits_true_private_pairs(self):
        base=CountCertificateCharter(6,"count_rotate_certificate")
        eligible=0
        for seed in range(1003300000,1003300050):
            physical=deal(6,Random(seed))
            target,prefix,left=opening_only(physical,6,base)
            if len(prefix)<3 or target>10:
                continue
            for p,hand in enumerate(left):
                self.assertTrue(prior_play_compatible(base,tuple(sorted(hand)),prefix,p))
            tables,mass,info=exact_public_team_plan_six(
                prefix,10000,2,"forward","h186_count_rotate_certificate","initial")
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
            H187CoherentCountSix(123)
        with self.assertRaises(ValueError):
            H187CoherentCountSix(10000,3)
        a,b=cohort(1003400000,2,audit=2)
        for key in a:
            self.assertEqual(len(a[key]),2)
            self.assertLessEqual(sum(a[key]),sum(b[key]))


if __name__=='__main__': unittest.main()
