"""Independent H440 source-literal, uncertainty and tamper skepticism."""
import json
from copy import deepcopy
import unittest

from h440_independent_h438_audit import ARCHIVE, archival_verify, matched, parse_flags


class H440IndependentAuditTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(ARCHIVE.read_text())

    def test_source_pooled_arithmetic(self):
        totals, result=archival_verify(self.data)
        self.assertEqual((totals["games"],totals["H196"],totals["H438"]),(600,154,154))
        self.assertEqual((result["rescues"],result["regressions"]),(3,3))
        self.assertAlmostEqual(result["exact_p_two_sided"],1)
        self.assertAlmostEqual(result["half95_pp"],0.8008342895165281,places=10)
        self.assertEqual(totals["strict_exact_mass_gain"],54)
        self.assertEqual(totals["transcript_changed"],18)

    def test_bad_winner_byte_is_rejected(self):
        x=deepcopy(self.data)
        c=x["cohorts"][0]
        h=c["flags_hex"]["H438"]
        c["flags_hex"]["H438"]=("00" if h[:2]=="01" else "01")+h[2:]
        with self.assertRaises(AssertionError):
            archival_verify(x)

    def test_corrupt_winner_count_is_rejected(self):
        x=deepcopy(self.data)
        x["cohorts"][1]["wins"]["H438"]+=1
        with self.assertRaises(AssertionError):
            archival_verify(x)

    def test_fake_first_witness_is_rejected(self):
        x=deepcopy(self.data)
        x["cohorts"][0]["first_witnesses"]["first_rescue"]+=1
        with self.assertRaises(AssertionError):
            archival_verify(x)

    def test_duplicate_cohort_or_nonbinary_byte_rejected(self):
        x=deepcopy(self.data)
        x["cohorts"][1]["start"]=x["cohorts"][0]["start"]
        with self.assertRaises(AssertionError):
            archival_verify(x)
        with self.assertRaises(AssertionError):
            parse_flags("ff"*300,300)


if __name__=="__main__":
    unittest.main()
