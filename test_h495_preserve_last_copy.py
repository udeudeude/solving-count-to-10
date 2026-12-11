"""Skeptical H495 tests: one-card engine, private/public boundary, frozen cohorts."""
import unittest
from collections import Counter
from random import Random

from game import deal
from h495_preserve_last_copy import (
    BLOCKS, PHASE, MODES, conserve_choice, PreserveLastCopy, trial)


def prefix(players, ranks):
    # Synthetic *public* past rows, never fed to an actual champion.
    return tuple((1, ((i % players, rank),), 1)
                 for i, rank in enumerate(
                     list(ranks) + [1] * (PHASE[players] - len(ranks))))


class H495Tests(unittest.TestCase):
    def test_authenticated_future_card_preserved_not_injected(self):
        for n in (4, 5, 6):
            history = prefix(n, [8, 8])
            hand = (2, 8)
            self.assertEqual(conserve_choice("last_copy",hand,6,history,8),2)
            self.assertEqual(conserve_choice("last_copy_far",hand,6,history,8),2)
            self.assertEqual(conserve_choice("scarce_copy",hand,6,history,8),2)
            self.assertEqual(conserve_choice("champion",hand,6,history,8),8)
            self.assertEqual(conserve_choice("last_copy",hand,6,history,2),2)
            self.assertEqual(conserve_choice("last_copy",hand,6,
                                              prefix(n,[8]),8),8)
            self.assertEqual(conserve_choice("scarce_copy",hand,6,
                                              prefix(n,[8]),8),2)
            self.assertEqual(conserve_choice("last_copy_far",(2,7),6,
                                              prefix(n,[7,7]),7),7)
            self.assertEqual(conserve_choice("last_copy",(7,8),6,history,8),8)
            self.assertEqual(conserve_choice("last_copy",hand,10,history,8),8)

    def test_certainty_and_no_hidden_hand_argument(self):
        for n in (4,5,6):
            hist = prefix(n,[9,9])
            self.assertEqual(conserve_choice("last_copy",(1,9),7,hist,9),1)
            self.assertEqual(conserve_choice("last_copy",(1,9),7,
                                              prefix(n,[9]),9),9)
            self.assertEqual(list(map(len,deal(n,Random(n+251)))),
                             [8,8,7,7] if n==4 else [30//n]*n)
            for mode in MODES[1:]:
                instance=PreserveLastCopy(n,mode)
                self.assertEqual(instance.changes["total"],0)

    def test_fresh_literal_original_smoke(self):
        for n in (4,5,6):
            result=trial(n,BLOCKS[n][0],2)
            self.assertTrue(result["original_deal_replayed"])
            self.assertEqual(result["games"],2)
            for mode in MODES:
                self.assertEqual(sum(bytes.fromhex(result["flags_hex"][mode])),
                                 result["wins"][mode])
            for mode in MODES[1:]:
                self.assertEqual(result["wins"][mode]-result["wins"]["champion"],
                                 result["against_champion"][mode]["net"])
            with self.assertRaises(ValueError):
                trial(n,BLOCKS[n][0]+31,2)

    def test_invalid_modes_and_phase_lengths(self):
        for n in (4,5,6):
            with self.assertRaises(ValueError):
                PreserveLastCopy(n,"champion")
            with self.assertRaises(ValueError):
                conserve_choice("wrong",(1,8),6,(),8)
        with self.assertRaises(ValueError):
            PreserveLastCopy(3,"last_copy")


if __name__=="__main__":
    unittest.main()
