"""Independent 4/5/6 exhaustive physical ranking and claimant-safety skeptic."""
import unittest
from fractions import Fraction
from itertools import product

from h344_original_seat_bias import (
    CAPS,closed_form,independent_physical_slots,run,
)


class OriginalSeatBiasSkepticalTests(unittest.TestCase):
    def test_all_original_30_slot_results(self):
        expected={4:(2646,2646,2436,2436),
                  5:(2116,)*5,6:(1810,)*6}
        for players,caps in CAPS.items():
            observed=independent_physical_slots(players)
            self.assertEqual(tuple(4060*x for x in observed),expected[players])
            self.assertEqual(tuple(closed_form(players,s)
                                   for s in range(players)),observed)

    def test_unique_claim_on_all_hidden_rank_allocation_patterns(self):
        for players,caps in CAPS.items():
            for quantities in product(range(4),repeat=players):
                if sum(quantities)!=3:continue
                if any(count>cap for count,cap in zip(quantities,caps)):
                    continue
                for nominee in range(players):
                    claimants=[s for s,q in enumerate(quantities)
                               if (s==nominee and q>0) or q==3]
                    self.assertLessEqual(len(claimants),1)

    def test_four_large_hand_advantage_and_no_symmetry_spoof(self):
        self.assertEqual(closed_form(4,0)-closed_form(4,2),
                         Fraction(210,4060))
        self.assertEqual(closed_form(5,0),closed_form(5,4))
        self.assertEqual(closed_form(6,0),closed_form(6,5))
        self.assertNotEqual(closed_form(4,0),closed_form(4,3))


if __name__=="__main__":
    unittest.main()
