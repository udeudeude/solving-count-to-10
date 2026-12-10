"""Independent H443 source, exact Fisher, masking and tamper tests."""
from copy import deepcopy
import json
import unittest

from h443_independent_cut_archive_audit import ARCHIVE, verify, fisher_two_sided, stratified


class H443Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=json.loads(ARCHIVE.read_text())

    def test_exact_source_counts_and_replicability(self):
        x=verify(self.source)
        self.assertEqual(x["original_deals"],1800)
        rates=x["by_players"]
        self.assertEqual((rates[4]["champion_win"],rates[5]["champion_win"],rates[6]["champion_win"]),
                         (463,348,145))
        self.assertEqual((rates[5]["unique_wins"],rates[5]["unique"],rates[5]["multiple_wins"],rates[5]["multiple"]),
                         (121,161,178,209))
        self.assertTrue(x["five_positive_both_blocks"])
        # Near miss under predeclared corrected 5%/3 multiplicity threshold.
        self.assertFalse(x["primary_five_threshold_pass"])
        self.assertGreater(rates[5]["fisher_p_two_sided"],0.05/3)
        self.assertLess(rates[5]["fisher_p_two_sided"],0.05)

    def test_fisher_relabeling_and_separate_strata(self):
        self.assertAlmostEqual(fisher_two_sided(1,9,9,1),fisher_two_sided(9,1,1,9))
        self.assertEqual(fisher_two_sided(1,1,1,1),1)
        result=verify(self.source)
        self.assertLess(result["stratified"]["unique_vs_multiple_odds_ratio"],1)

    def test_corrupted_winner_is_rejected(self):
        x=deepcopy(self.source)
        f=x["records"][0]["flags_hex"]["champion"]
        x["records"][0]["flags_hex"]["champion"]=("00" if f[:2]=="01" else "01")+f[2:]
        with self.assertRaises(AssertionError):verify(x)

    def test_corrupted_cut_mask_is_rejected(self):
        x=deepcopy(self.source)
        f=x["records"][2]["absolute_cut_mask_u16_hex"]
        x["records"][2]["absolute_cut_mask_u16_hex"]="ffff"+f[4:]
        with self.assertRaises(AssertionError):verify(x)

    def test_corrupted_source_statistics_and_job_identity_rejected(self):
        x=deepcopy(self.source)
        x["records"][3]["counts"]["multiple_wins"]+=1
        with self.assertRaises(AssertionError):verify(x)
        y=deepcopy(self.source)
        y["records"][3]["source_job_id"]=111
        with self.assertRaises(AssertionError):verify(y)

    def test_duplicate_start_and_nonbinary_rejected(self):
        x=deepcopy(self.source)
        x["records"][1]["start"]=x["records"][0]["start"]
        with self.assertRaises(AssertionError):verify(x)
        y=deepcopy(self.source)
        y["records"][0]["flags_hex"]["oracle"]="ff"+y["records"][0]["flags_hex"]["oracle"][2:]
        with self.assertRaises(AssertionError):verify(y)


if __name__=="__main__":
    unittest.main()
