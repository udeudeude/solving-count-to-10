"""Adversarial independent archival and tamper checks for H410."""
import copy,json,unittest
from h411_independent_h410_archive import PATH,verify

class H411Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(PATH.read_text())
    def test_all_six_original_source_records(self):
        r=verify(self.data)
        self.assertEqual(set(r),(4,5,6))
        for p in (4,5,6):
            self.assertEqual(r[p]["wins"]["champion"],r[p]["wins"]["dominance"])
    def test_tamper_single_winner_byte(self):
        d=copy.deepcopy(self.data)
        f=d["records"][0]["flags_hex"]["dominance"]
        d["records"][0]["flags_hex"]["dominance"]=("01" if f[:2]=="00" else "00")+f[2:]
        with self.assertRaises(AssertionError):verify(d)
    def test_tamper_win_count(self):
        d=copy.deepcopy(self.data)
        d["records"][0]["wins"]["champion"]+=1
        with self.assertRaises(AssertionError):verify(d)
    def test_tamper_original_seed_and_job(self):
        for key,value in (("start",20405399999),("job_id",self.data["records"][1]["job_id"])):
            d=copy.deepcopy(self.data)
            d["records"][0][key]=value
            with self.assertRaises(AssertionError):verify(d)
    def test_tamper_paired_stat(self):
        d=copy.deepcopy(self.data)
        d["records"][0]["paired"]["dominance"]["exact_p_two_sided"]=0.5
        with self.assertRaises(AssertionError):verify(d)

if __name__=="__main__":unittest.main()
