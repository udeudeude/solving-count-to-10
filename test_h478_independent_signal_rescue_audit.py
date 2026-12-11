"""Skeptical independent physical, tamper and no-leak tests for H478."""
import copy
import unittest
from collections import Counter

from h478_independent_signal_rescue_audit import (
    PHASE, SEEDS, LABELS, physical_dealer, after_prefix, update,
    independent_terminal, source_mirror, exact_compare)


class IndependentH478Tests(unittest.TestCase):
    def test_original_all_counts_and_four_unused(self):
        for n in (4,5,6):
            for k in range(12):
                h=physical_dealer(n,22100000+n*100+k)
                self.assertEqual(Counter(v for row in h for v in row),
                                 Counter({r:3 for r in range(1,11)}))
                self.assertEqual(tuple(map(len,h)),
                                 (8,8,7,7) if n==4 else (30//n,)*n)
            self.assertEqual(PHASE[n],{4:6,5:4,6:3}[n])
        # FOUR has no eighth selectable row, even with a remaining 10.
        self.assertFalse(independent_terminal(
            4,10,[[2,10],[2,10],[2],[2]],[2,2,2,2]))

    def test_singletons_and_collision(self):
        self.assertEqual(update(7,[7,8,9,1]),10)
        self.assertEqual(update(7,[7,7,8,9]),7)
        self.assertEqual(update(10,[10,1,2,3]),11)
        self.assertEqual(update(10,[10,10,2,3]),10)

    def test_literal_archive_byte_tamper_rejected(self):
        for n in (4,5,6):
            mirror=source_mirror(n,SEEDS[n][0],2)
            original={"experiment":"H477","original_physical_replay":True,
                      **copy.deepcopy(mirror)}
            self.assertTrue(exact_compare(original,mirror))
            for path in ("champion_flags_hex","one_flip_loss_flags_hex"):
                corrupted=copy.deepcopy(original)
                corrupted[path] = "f" + corrupted[path][1:]
                with self.assertRaises(AssertionError):
                    exact_compare(corrupted,mirror)
            corrupted=copy.deepcopy(original)
            corrupted["counts"]["games"]=3
            with self.assertRaises(AssertionError):
                exact_compare(corrupted,mirror)
            corrupted=copy.deepcopy(original)
            corrupted["opportunity_flags_hex"][LABELS[0]]="f"*4
            with self.assertRaises(AssertionError):
                exact_compare(corrupted,mirror)
            corrupted=copy.deepcopy(original)
            corrupted["witnesses"]["made_up"]={"recipients":[0]}
            with self.assertRaises(AssertionError):
                exact_compare(corrupted,mirror)

    def test_alternate_seat_changes_consume_only_own_card(self):
        # The auditor has access to a complete residual hand only after
        # actual play. Counterfactual cards must be physically present.
        h=[[10,1]]+[[2,2] for _ in range(4)]
        self.assertTrue(independent_terminal(5,10,h,[10,2,2,2,2]))
        with self.assertRaises(AssertionError):
            independent_terminal(5,10,h,[9,2,2,2,2])


if __name__=="__main__":
    unittest.main()
