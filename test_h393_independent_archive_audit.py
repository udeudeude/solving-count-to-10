"""H393 verifies tamper detection on independently recomputed source."""
import json
import unittest
from copy import deepcopy
from h393_independent_archive_audit import ARCHIVE,verify
class OriginalCensusAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive=json.loads(ARCHIVE.read_text())
    def test_complete_census_independently_reconstructs(self):
        output=verify(self.archive)
        self.assertEqual(output[5]["strict_changed"],213)
        self.assertEqual(output[6]["strict_changed"],1)
    def test_tamper_binary_source_rejected(self):
        bad=deepcopy(self.archive)
        x=bad["raw_original_source_records"][0]
        obj=json.loads(x["stdout_json"])
        val=obj["binary_flags_hex"]["strict_changed"]
        obj["binary_flags_hex"]["strict_changed"]="02"+val[2:]
        x["stdout_json"]=json.dumps(obj)
        with self.assertRaises(AssertionError):
            verify(bad)
    def test_tamper_independent_pool_rejected(self):
        bad=deepcopy(self.archive)
        bad["independently_recomputed_pooled_20000_per_count"]["5"]["strict_changed"]+=1
        with self.assertRaises(AssertionError):
            verify(bad)
if __name__=="__main__":
    unittest.main()
