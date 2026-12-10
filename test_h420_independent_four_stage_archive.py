import json,unittest
from copy import deepcopy
from h420_independent_four_stage_archive import FILE,verify

class H420Archive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=json.loads(FILE.read_text())

    def test_original_source_cross_archive_and_forensic_witnesses(self):
        r=verify(self.source)
        self.assertEqual((r["champion"],r["oracle_after_five"],r["oracle_after_six"]), (464,530,466))
        self.assertEqual(r["newly_irreversible_at_six"],64)

    def test_one_flipped_feasibility_byte_rejected(self):
        d=deepcopy(self.source)
        s=d["records"][0]["flags_hex"]["feasible_after_five"]
        d["records"][0]["flags_hex"]["feasible_after_five"]=("01" if s[:2]=="00" else "00")+s[2:]
        with self.assertRaises(AssertionError):verify(d,physical_witness=False)

    def test_one_radius_count_tamper_rejected(self):
        d=deepcopy(self.source)
        d["records"][0]["critical_sixth_radii"]["1"]+=1
        with self.assertRaises(AssertionError):verify(d,physical_witness=False)

    def test_cross_archive_oracle_bit_tamper_rejected(self):
        d=deepcopy(self.source)
        d["records"][0]["flags_hex"]["feasible_after_six"]="01"+d["records"][0]["flags_hex"]["feasible_after_six"][2:]
        with self.assertRaises(AssertionError):verify(d,physical_witness=False)

    def test_reused_job_id_rejected(self):
        d=deepcopy(self.source)
        d["records"][1]["source_job_id"]=d["records"][0]["source_job_id"]
        with self.assertRaises(AssertionError):verify(d,physical_witness=False)

if __name__=="__main__":unittest.main()
