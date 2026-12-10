"""H413 adversarial tamper and cross-source validation."""
import copy,json,unittest
from h413_independent_h412_causal_archive import PATH,H411,verify

class H413Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(PATH.read_text())
        cls.source=json.loads(H411.read_text())
    def test_all_real_replays_and_case_ledger(self):
        result=verify(self.data,self.source)
        self.assertEqual(set(result),{4,5,6})
    def test_tampered_hypothetical_winning_count_rejected(self):
        d=copy.deepcopy(self.data)
        d["records"][0]["changed_positions"][0]["oracle_winning"]=-1
        with self.assertRaises(AssertionError):verify(d,self.source)
    def test_tampered_source_seed_flag_rejected(self):
        d=copy.deepcopy(self.data)
        d["records"][0]["changed_positions"][0]["seed"]+=1
        with self.assertRaises(AssertionError):verify(d,self.source)
    def test_tampered_causal_accounting_rejected(self):
        d=copy.deepcopy(self.data)
        d["records"][0]["stats"]["changed_positions"]+=1
        with self.assertRaises(AssertionError):verify(d,self.source)
    def test_tampered_original_winner_source_rejected(self):
        d=copy.deepcopy(self.source)
        d["records"][0]["wins"]["champion"]+=1
        with self.assertRaises(AssertionError):verify(self.data,d)

if __name__=="__main__":unittest.main()
