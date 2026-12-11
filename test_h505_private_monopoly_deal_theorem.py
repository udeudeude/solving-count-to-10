"""Skeptical H505 original physical 30-card seat-position enumeration."""
import unittest
from fractions import Fraction
from math import comb
from h505_private_monopoly_deal_theorem import (
    CAPACITY,closed_form,independent_exact_enumerator)


class PhysicalRankConcentration(unittest.TestCase):
    def test_original_sizes_only(self):
        self.assertEqual(CAPACITY[4],(8,8,7,7))
        self.assertEqual(CAPACITY[5],(6,)*5)
        self.assertEqual(CAPACITY[6],(5,)*6)
    def test_exact_combinatorial_enumeration(self):
        for n in (4,5,6):
            a=closed_form(n);b=independent_exact_enumerator(n)
            self.assertEqual(a["all_three"],b["all_three"])
            self.assertEqual(a["at_least_two"],b["at_least_two"])
    def test_expected_ranks_are_exact_marginal_not_wins(self):
        expected={4:(182,2380),5:(100,1900),6:(60,1560)}
        for n,(allthree,pair) in expected.items():
            p=closed_form(n)
            self.assertEqual(p["all_three"],Fraction(allthree,comb(30,3)))
            self.assertEqual(p["at_least_two"],Fraction(pair,comb(30,3)))
            self.assertEqual(p["expected_monopolized_ranks"],10*p["all_three"])
            self.assertEqual(p["expected_collocated_pair_ranks"],10*p["at_least_two"])
    def test_monotonic_deal_capacity_effect(self):
        self.assertGreater(closed_form(4)["all_three"],
                           closed_form(5)["all_three"])
        self.assertGreater(closed_form(5)["all_three"],
                           closed_form(6)["all_three"])


if __name__=="__main__":unittest.main()
