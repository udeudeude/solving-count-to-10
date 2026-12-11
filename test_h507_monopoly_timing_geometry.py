"""Independent skepticism for H507 terminal-monopoly timing geometry."""
import unittest
from h507_monopoly_timing_geometry import (
    counted_after, two_rows, witness, exhaustive_four_last_row)


class H507GeometryTests(unittest.TestCase):
    def test_progress_when_private_monopolist_plays_target(self):
        for target in range(1,11):
            others=[x for x in (1,2,3,4,9,10) if x!=target]
            original=counted_after(target, [target-1] + others)
            changed=counted_after(target, [target] + others)
            self.assertEqual(original,target)
            self.assertGreater(changed,target)

    def test_genuine_original_deck_five_six_residual_counterexamples(self):
        for n in (5,6):
            result=witness(n)
            self.assertTrue(result["full_30_card_deal_verified"])
            self.assertEqual(len(result["original_deck_prefix"]),4 if n==5 else 3)
            self.assertTrue(result["control_win"])
            self.assertFalse(result["monopoly_override_win"])
            self.assertEqual(result["control_targets"],(8,11))
            self.assertEqual(result["override_targets"],(9,9))

    def test_four_final_no_regression(self):
        self.assertGreater(exhaustive_four_last_row(),1000)

    def test_singleton_chain_count(self):
        self.assertEqual(counted_after(8,[8,9,10,1]),11)
        self.assertEqual(counted_after(8,[8,9,9,10]),9)
        self.assertEqual(two_rows(8,(9,1,2,3,5),(8,9,10,4,6))[0],True)


if __name__=="__main__":
    unittest.main()
