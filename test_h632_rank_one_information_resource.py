"""Skeptical original-slot and occupancy weighted information verifier."""
import unittest
from math import comb
from collections import Counter
from itertools import combinations
import h632_rank_one_information_resource as x

class H632Skeptics(unittest.TestCase):
    def test_two_independent_exact_enumerators(self):
        r=x.run()
        self.assertEqual(r["original_physical_rank1_slots"],4060)
        self.assertAlmostEqual(r["mean_conditional_information_gain_bits"],
                               0.4559161765479573,places=11)
        self.assertAlmostEqual(r["claimant_subset_entropy_gain_bits"],
                               0.574304221245315,places=11)
        self.assertAlmostEqual(r["expected_additional_rank1_cards_spent"],
                               1500/4060)
    def test_full_public_subset_card_consumption_identity(self):
        slots=[i for i in range(6) for _ in range(5)]
        delta=0
        for triple in combinations(range(30),3):
            count=[sum(slots[k]==seat for k in triple) for seat in range(6)]
            one=x.observed(count,x.ROLES["one"])
            two=x.observed(count,x.ROLES["two"])
            self.assertEqual(len(two)-len(one),count[3]==1)
            delta+=len(two)-len(one)
        self.assertEqual(delta,5*comb(25,2))
    def test_original_rank1_cards_uniform_given_own_complete_hand(self):
        from game import deal
        from random import Random
        for seed in range(200):
            hands=deal(6,Random(21632000000+seed))
            self.assertEqual(tuple(map(len,hands)),(5,)*6)
            self.assertEqual(sum(h.count(1) for h in hands),3)
            for mode,nominees in x.ROLES.items():
                claim=x.observed([h.count(1) for h in hands],nominees)
                self.assertLessEqual(len(claim),2)
                for seat in claim:self.assertIn(1,hands[seat])

if __name__=="__main__":unittest.main()
