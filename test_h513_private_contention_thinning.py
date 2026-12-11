"""Skeptical independent H513 original 30-card enumeration and global calculus."""
import unittest
from math import isclose
from h513_private_contention_thinning import (
    classes, success, closed_form_best, independent_distribution)


class H513Tests(unittest.TestCase):
    def test_exact_4060_original_physical_classes(self):
        self.assertEqual(classes(4),{"three_distinct":1680,"two_distinct":2198,"one_owner":182})
        self.assertEqual(classes(5),{"three_distinct":2160,"two_distinct":1800,"one_owner":100})
        self.assertEqual(classes(6),{"three_distinct":2500,"two_distinct":1500,"one_owner":60})
        with self.assertRaises(ValueError):
            classes(3)

    def test_independent_physical_position_and_coin_enumeration(self):
        for n in (4,5,6):
            a=closed_form_best(n)
            for q1,q2,q3 in ((a["optimal_q_one_copy"],1.,1.),
                             (1/3,1/3,1/3),(1/3,1/2,1.),
                             (0.,1.,1.),(1.,0.,1.),(.43,.67,.83)):
                self.assertTrue(isclose(success(n,q1,q2,q3),
                                        independent_distribution(n,q1,q2,q3),
                                        rel_tol=0,abs_tol=3e-13),
                                (n,q1,q2,q3))
            self.assertGreater(a["optimal_singleton_probability"],a["uniform_one_third"])
            self.assertGreater(a["optimal_singleton_probability"],a["multiplicity_naive"])
            self.assertGreater(a["multiplicity_naive"],a["always_play"])

    def test_global_maximum_against_grid_and_extreme_rules(self):
        for n in (4,5,6):
            best=closed_form_best(n)["optimal_singleton_probability"]
            # Independent numerical adversarial grid checks support the
            # exact derivative/global-boundary proof in documentation.
            for i in range(101):
                q=i/100
                for j in range(11):
                    v=success(n,q,j/10,1.)
                    self.assertLessEqual(v,best+1e-12,(n,q,j,v,best))
            self.assertAlmostEqual(success(n,1,1,1),
                                   classes(n)["one_owner"]/4060,places=13)
            self.assertEqual(success(n,0,0,0),0)
            with self.assertRaises(ValueError):
                success(n,-.1,.5)

    def test_expected_optima(self):
        for n,q,expected in ((4,.16022665888540785,.6397330624262269),
                             (5,.21533119974244660,.5841196139605765),
                             (6,.24502964531088280,.5517046664624744)):
            a=closed_form_best(n)
            self.assertAlmostEqual(a["optimal_q_one_copy"],q,places=13)
            self.assertAlmostEqual(a["optimal_singleton_probability"],expected,places=13)


if __name__=="__main__":
    unittest.main()
