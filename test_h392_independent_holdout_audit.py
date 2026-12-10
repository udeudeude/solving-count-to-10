"""H392 independent original 6000 holdout audit and deliberate tamper tests."""
import json
import unittest
from copy import deepcopy
from h392_independent_holdout_audit import ARCHIVE,verify
class H392AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(ARCHIVE.read_text())
    def test_original_recomputed_passes(self):
        d=verify(self.data)
        self.assertEqual((d["old_wins"],d["candidate_wins"]),(4604,4673))
    def test_source_one_seed_tamper_rejected(self):
        a=deepcopy(self.data)
        rec=a["original_raw_job_records"][0]
        o=json.loads(rec["stdout_json"])
        val=o["candidate"]["flags_hex"]
        o["candidate"]["flags_hex"]="01" + val[2:] if val[:2]=="00" else "00"+val[2:]
        rec["stdout_json"]=json.dumps(o)
        with self.assertRaises(AssertionError):
            verify(a)
    def test_independent_pool_tamper_rejected(self):
        a=deepcopy(self.data)
        a["independent_pooled_6000"]["H384_wins"]+=1
        with self.assertRaises(AssertionError):
            verify(a)
    def test_development_seed_tamper_rejected(self):
        a=deepcopy(self.data)
        a["original_raw_job_records"][0]["start"]=20402500000
        with self.assertRaises(AssertionError):
            verify(a)
if __name__=="__main__":
    unittest.main()
