"""Independent exhaustive original-deck rank-one topology verification."""
import unittest
from h179_rank_one_topology_standard import (
    HANDS, occupancy_counts, enumerate_occupancy, exact_stochastic_claim)


class H179Tests(unittest.TestCase):
    def test_exhaustive_independent_card_position_enumeration(self):
        expected={4:(182,2198,1680),5:(100,1800,2160),
                  6:(60,1500,2500)}
        for players in (4,5,6):
            with self.subTest(players=players):
                self.assertEqual(occupancy_counts(HANDS[players]),expected[players])
                self.assertEqual(enumerate_occupancy(HANDS[players]),expected[players])

    def test_optimized_local_claim_probability_and_cost(self):
        for players in (4,5,6):
            with self.subTest(players=players):
                r=exact_stochastic_claim(players)
                p=r["optimal_local_claim_probability"]
                self.assertGreater(p,0.35)
                self.assertLess(p,0.45)
                self.assertGreater(r["optimal_local_exactly_one_probability"],0.44)
                self.assertLess(r["optimal_local_immediately_fatal_probability"],0.04)
                self.assertLess(r["all_claim_once_probability"],0.05)
                self.assertGreater(r["all_claim_immediately_fatal_probability"],0.4)

    def test_preserves_four_unequal_hands(self):
        self.assertEqual(HANDS[4],(8,8,7,7))

if __name__=="__main__":
    unittest.main()
