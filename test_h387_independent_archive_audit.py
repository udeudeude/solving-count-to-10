"""Independent H387 verifier tamper rejection, never import playing strategy."""
import json
import unittest
from copy import deepcopy
from h387_independent_archive_audit import ARCHIVE, PRIOR, verify
class TestIndependentArchive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original=json.loads(ARCHIVE.read_text())
        cls.prior=json.loads(PRIOR.read_text())
    def test_original_archive_passes(self):
        record=verify(self.original,self.prior)
        self.assertEqual(record["H385"]["H262_wins"],2330)
        self.assertEqual(record["H386"]["rescue_changed_first_six"],4)
    def test_tamper_development_flag_detected(self):
        altered=deepcopy(self.original)
        row=next(x for x in altered["source_stdout_records"] if x["experiment"]=="H385")
        data=json.loads(row["stdout_json"])
        val=data["policies"]["H384_bayes"]["flags_hex"]
        data["policies"]["H384_bayes"]["flags_hex"]=(
            ("01" if val[:2]=="00" else "00")+val[2:])
        row["stdout_json"]=json.dumps(data)
        with self.assertRaises(AssertionError):
            verify(altered,self.prior)
    def test_tamper_historical_original_flag_detected(self):
        altered=deepcopy(self.original)
        row=next(x for x in altered["source_stdout_records"] if x["experiment"]=="H386")
        data=json.loads(row["stdout_json"])
        val=data["binary_flags_hex"]["H384"]
        data["binary_flags_hex"]["H384"]=(
            ("01" if val[:2]=="00" else "00")+val[2:])
        row["stdout_json"]=json.dumps(data)
        with self.assertRaises(AssertionError):
            verify(altered,self.prior)
if __name__=="__main__":
    unittest.main()
