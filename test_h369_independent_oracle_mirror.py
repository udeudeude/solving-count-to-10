"""Independently check backward H369 genie against physical H366/H367 cases."""
from collections import Counter
from random import Random
import unittest
from h369_independent_oracle_mirror import (first_row_outcomes,
    independently_advance, verify_block)
from h366_terminal_synergy_atlas import WITNESSES
from h367_four_legal_synergy import RESIDUAL

class H369Skeptic(unittest.TestCase):
    def test_all_constructed_five_six_outcomes_agree(self):
        for n in (5,6):
            w=WITNESSES[n]
            wins=first_row_outcomes(w["target"],w["private_pairs"])
            masks=[]
            for m in range(1<<n):
                row=tuple(pair[(m>>i)&1] for i,pair in enumerate(w["private_pairs"]))
                if row in wins:
                    masks.append(m)
            self.assertEqual(tuple(masks),w["all_winning_masks"])

    def test_unequal_four_seven_round_oracle(self):
        good=first_row_outcomes(5,RESIDUAL)
        self.assertEqual(good,{(2,5,7,6),(8,5,7,6)})
        self.assertNotIn((2,8,10,1),good)

    def test_correct_unique_advance_even_when_high_card_is_early(self):
        self.assertEqual(independently_advance(1,(1,2,3,5,6,7)),4)
        self.assertEqual(independently_advance(5,(5,5,6,7,8)),5)
        self.assertEqual(independently_advance(7,(7,8,9,10)),11)
        self.assertEqual(independently_advance(10,(10,10,10)),10)

    def test_only_registered_block_lengths(self):
        with self.assertRaises(AssertionError):
            verify_block(5, 20253660000, 0)
        with self.assertRaises(AssertionError):
            verify_block(3, 20253660000, 100)

if __name__=="__main__":
    unittest.main()
