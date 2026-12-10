"""H447 independent skeptical original archive, permutation, tamper tests."""
import unittest
from copy import deepcopy
import json
from h447_independent_public_surplus_audit import (
    ARCHIVE,STARTS,verify_archive,record_rows,u_within_target,
    one_sided_conditional_permutation,
)

class H447Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=json.loads(ARCHIVE.read_text())

    def test_exact_original_six_source_sets(self):
        expected={(p,s) for p,ss in STARTS.items() for s in ss}
        actual={(r["players"],r["start"]) for r in self.source["records"]}
        self.assertEqual(actual,expected)
        self.assertEqual(len(self.source["records"]),6)

    def test_full_original_bytes_and_primary_computation(self):
        r=verify_archive(self.source,permutations=250)
        self.assertEqual(r["original_games"],1800)
        self.assertEqual(len(r["primaries"]),2)
        self.assertEqual(r["threshold"],0.025)

    def test_tampered_winner_is_rejected(self):
        x=deepcopy(self.source)
        original=x["records"][0]["source_data"]["flags_hex"]["champion"]
        first="00" if original[:2]!="00" else "01"
        x["records"][0]["source_data"]["flags_hex"]["champion"]=first+original[2:]
        with self.assertRaises(AssertionError):
            verify_archive(x,permutations=5)

    def test_corrupted_cut_mask_rejected(self):
        x=deepcopy(self.source)
        rec=x["records"][0]["source_data"]
        original=rec["absolute_cut_mask_u16_hex"]
        # force every mask zero; source flag classification can no longer agree
        rec["absolute_cut_mask_u16_hex"]="00"*600
        with self.assertRaises(AssertionError):
            verify_archive(x,permutations=5)

    def test_stratified_orientation_and_ties(self):
        rows=[dict(target=1,spare=2,champion=1),
              dict(target=1,spare=2,champion=0),
              dict(target=1,spare=4,champion=1),
              dict(target=2,spare=9,champion=1),
              dict(target=2,spare=0,champion=0)]
        u,n=u_within_target(rows,"champion")
        self.assertEqual((u,n),(5,3))
        upper=one_sided_conditional_permutation(rows,"champion",True,B=50)
        self.assertEqual(upper["comparable_pairs"],3)
        self.assertGreaterEqual(upper["one_sided_p"],1/51)
        self.assertLessEqual(upper["one_sided_p"],1)

if __name__=="__main__":
    unittest.main()
