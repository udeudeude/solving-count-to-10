"""Independent tamper tests of H404 source records."""
import unittest,copy,json
from h406_independent_h404_archive_audit import verify,ARCHIVE
class AuditTests(unittest.TestCase):
    def setUp(self):self.data=json.loads(ARCHIVE.read_text())
    def test_original_source_archive(self):
        self.assertEqual(verify(self.data)["silent_rescue"],7)
    def test_altered_prior_effect_detected(self):
        x=copy.deepcopy(self.data)
        x["source_records"][0]["source"]["counts"]["silent_rescue_old_prior_planner_also_wins"]=3
        with self.assertRaises(AssertionError):verify(x)
    def test_changed_historical_seed_detected(self):
        x=copy.deepcopy(self.data)
        x["source_records"][0]["source"]["start"]=20404400000
        with self.assertRaises(AssertionError):verify(x)
    def test_removed_source_subset_detected(self):
        x=copy.deepcopy(self.data)
        x["source_records"].pop()
        with self.assertRaises(AssertionError):verify(x)
if __name__=="__main__":unittest.main()
