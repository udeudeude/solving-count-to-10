"""Independent checks of H509 obsolete-vs-future temporal dominance."""
import unittest
from h509_terminal_obsolete_dominance import (
    count,terminal_choice,original_strict_rescue_witness,
    exhaustive_obsolete_no_regression)
from h507_monopoly_timing_geometry import witness as future_regression


class H509Tests(unittest.TestCase):
    def test_exact_real_30_card_five_six_rescue(self):
        for n in (5,6):
            r=original_strict_rescue_witness(n)
            self.assertTrue(r["full_original_deck"])
            self.assertFalse(r["baseline_win"])
            self.assertTrue(r["obsolete_claim_win"])
            self.assertEqual(r["prefix_targets"][-1][1],8)

    def test_public_conditional_exhaustion(self):
        for n in (5,6):
            result=exhaustive_obsolete_no_regression(n)
            self.assertGreater(result["baseline_winning"],0)
            self.assertGreater(result["rescues"],0)
            self.assertEqual(result["regressions"],0)

    def test_future_rank_can_regress_with_same_unique_target(self):
        for n in (5,6):
            result=future_regression(n)
            self.assertTrue(result["full_30_card_deal_verified"])
            self.assertTrue(result["control_win"])
            self.assertFalse(result["monopoly_override_win"])

    def test_nonunique_count_and_conditional_rows(self):
        self.assertEqual(count(8,(8,9,10,1)),11)
        self.assertEqual(count(8,(8,9,9,10)),9)
        self.assertEqual(terminal_choice(
            8,(1,9,10,4,6),(8,2,3,5,7))[0],False)


if __name__=="__main__":
    unittest.main()
