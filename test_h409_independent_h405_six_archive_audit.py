"""Adversarial tamper checks of H405 original SIX physical source archive."""
import copy,json,unittest
from h409_independent_h405_six_archive_audit import verify,ARCHIVE
class Tests(unittest.TestCase):
    def setUp(self):self.d=json.loads(ARCHIVE.read_text())
    def test_complete_source(self):
        self.assertEqual(verify(self.d)["capped_original_prefixes"],49)
    def test_false_original_flag_detected(self):
        d=copy.deepcopy(self.d)
        s=d["cohorts"][0]["source_result"]
        b=bytearray.fromhex(s["flags_hex"]["frontier"])
        b[12]^=1
        s["flags_hex"]["frontier"]=b.hex()
        with self.assertRaises(AssertionError):verify(d)
    def test_wrong_capped_count_detected(self):
        d=copy.deepcopy(self.d)
        d["cohorts"][0]["source_result"]["mechanism_counts"]["capped_prefixes"]=24
        with self.assertRaises(AssertionError):verify(d)
    def test_fabricated_winner_detected(self):
        d=copy.deepcopy(self.d)
        d["cohorts"][1]["source_result"]["wins"]["H196"]=81
        with self.assertRaises(AssertionError):verify(d)
if __name__=="__main__":unittest.main()
