"""Tamper tests for genuine 6000 untouched original FIVE championship holdout."""
import unittest,copy,json
from h407_independent_h403_virgin_audit import verify,ARCHIVE
class Tests(unittest.TestCase):
    def setUp(self):self.doc=json.loads(ARCHIVE.read_text())
    def test_frozen_original_holdout(self):
        self.assertEqual(verify(self.doc)["chosen_qualified_candidate"],"H398_shadow")
    def test_one_actual_winner_byte_tamper_rejected(self):
        d=copy.deepcopy(self.doc)
        a=d["source_cohorts"][0]["source_result"]
        raw=bytearray.fromhex(a["flags_hex"]["H398_shadow"])
        raw[44]^=1
        a["flags_hex"]["H398_shadow"]=raw.hex()
        with self.assertRaises(AssertionError):verify(d)
    def test_fake_original_seed_rejected(self):
        d=copy.deepcopy(self.doc)
        d["source_cohorts"][0]["source_result"]["start"]+=1
        with self.assertRaises(AssertionError):verify(d)
    def test_premature_h396_selection_rejected(self):
        d=copy.deepcopy(self.doc)
        d["independent_pooled"]["H398_vs_H396"]["p_two_sided"]=0.0001
        with self.assertRaises(AssertionError):verify(d)
    def test_source_false_replay_rejected(self):
        d=copy.deepcopy(self.doc)
        d["source_cohorts"][0]["source_result"]["every_arm_independently_physically_replayed"]=False
        with self.assertRaises(AssertionError):verify(d)
if __name__=="__main__":unittest.main()
