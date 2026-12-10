import unittest, json
from copy import deepcopy
from h418_independent_h417_archive import FILE,verify

class H418Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(FILE.read_text())

    def test_independent_source_flags_and_original_witness_replays(self):
        res=verify(self.data)
        self.assertEqual(res[4]["hindsight_extra"],2)
        self.assertEqual(res[5]["hindsight_extra"],79)
        self.assertEqual(res[6]["hindsight_extra"],94)

    def test_tampered_winner_flag_rejected(self):
        bad=deepcopy(self.data)
        f=bad["records"][0]["winner_flags_hex"]["champion_win"]
        bad["records"][0]["winner_flags_hex"]["champion_win"] = (
            ("01" if f[:2]=="00" else "00")+f[2:])
        with self.assertRaises(AssertionError):verify(bad,False)

    def test_tampered_radius_rejected(self):
        bad=deepcopy(self.data)
        row=next(r for r in bad["records"] if r["players"]==6)
        row["rescue_radii"]["1"]+=1
        with self.assertRaises(AssertionError):verify(bad,False)

    def test_duplicate_source_job_rejected(self):
        bad=deepcopy(self.data)
        bad["records"][1]["source_job_id"]=bad["records"][0]["source_job_id"]
        with self.assertRaises(AssertionError):verify(bad,False)

    def test_witness_target_tamper_rejected(self):
        bad=deepcopy(self.data)
        row=next(r for r in bad["records"] if r["players"]==5)
        witness=next(iter(row["first_witnesses"].values()))
        witness["target"]+=1
        with self.assertRaises(AssertionError):verify(bad,True)

if __name__=="__main__":unittest.main()
