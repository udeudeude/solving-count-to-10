"""Tamper-detection checks of 3000 frozen source original game outcomes."""
import unittest,copy,json
from h402_independent_h400_audit import verify,ARCHIVE

class H402Tests(unittest.TestCase):
    def setUp(self): self.data=json.loads(ARCHIVE.read_text())
    def test_complete_original_verified(self):
        self.assertEqual(verify(self.data)["wins"]["H398_shadow"],1567)
    def test_changed_original_flag_detected(self):
        d=copy.deepcopy(self.data)
        c=d["cohorts"][0]["source"]
        b=bytearray.fromhex(c["flags_hex"]["H396_bayes"])
        b[61]^=1
        c["flags_hex"]["H396_bayes"]=b.hex()
        with self.assertRaises(AssertionError):verify(d)
    def test_changed_source_job_or_seed_detected(self):
        d=copy.deepcopy(self.data)
        d["cohorts"][0]["source"]["start"]+=1
        with self.assertRaises(AssertionError):verify(d)
    def test_regression_counter_tamper_detected(self):
        d=copy.deepcopy(self.data)
        d["cohorts"][1]["source"]["paired_vs_H216"]["H396_bayes"]["regressions"]=11
        with self.assertRaises(AssertionError):verify(d)

if __name__=="__main__":unittest.main()
