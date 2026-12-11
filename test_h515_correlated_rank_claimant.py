"""H515 physically independent 4060-card-position exact coalition theorem checks."""
import unittest
from itertools import combinations
from math import comb
from h515_correlated_rank_claimant import (
    TOTAL,sizes,exact_one_count,by_physical_position,optimal_public_coalition)
from h513_private_contention_thinning import closed_form_best


class H515Tests(unittest.TestCase):
    def test_true_unequal_original_four_hands(self):
        self.assertEqual(sizes(4),(8,8,7,7))
        self.assertEqual(sizes(5),(6,6,6,6,6))
        self.assertEqual(sizes(6),(5,5,5,5,5,5))
        with self.assertRaises(ValueError):
            sizes(3)
        self.assertEqual(TOTAL,4060)

    def test_exact_original_physical_triples_every_coalition(self):
        for n in (4,5,6):
            for k in range(1,n+1):
                for seats in combinations(range(n),k):
                    self.assertEqual(exact_one_count(n,seats),
                                     by_physical_position(n,seats),(n,seats))
        for n in (4,5,6):
            with self.assertRaises(ValueError):
                exact_one_count(n,())
            with self.assertRaises(ValueError):
                exact_one_count(n,(n,))

    def test_winning_pair_and_long_four_results(self):
        # FOUR winner can have only one designated long-hand member.
        x=optimal_public_coalition(4)
        self.assertEqual(x["best_count"],2520)
        self.assertEqual(len(x["best_seats"]),1)
        self.assertIn(x["best_seats"][0],(0,1))
        self.assertLess(x["best_probability"],closed_form_best(4)["optimal_singleton_probability"])
        for n,expected in ((5,2416),(6,2320)):
            z=optimal_public_coalition(n)
            self.assertEqual(z["best_count"],expected)
            self.assertEqual(z["best_fixed_coalition_size"],2)
            self.assertGreater(z["best_probability"],closed_form_best(n)["optimal_singleton_probability"])
        self.assertEqual(x["coalitions_exhausted"],15)
        self.assertEqual(optimal_public_coalition(6)["coalitions_exhausted"],63)

    def test_closed_form_for_two_selected_identical_hands(self):
        for n,L in ((5,6),(6,5)):
            s=exact_one_count(n,(0,1))
            # Exactly one of the two designated seats owns >=1 card
            self.assertEqual(s,2*(comb(30-L,3)-comb(30-2*L,3)))


if __name__=="__main__":
    unittest.main()
