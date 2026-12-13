"""Tamper-resistant archive and independent genuine-deal early certificates."""
import copy,json,unittest
from pathlib import Path
from h627_h626_archive_audit import check,verify_original_witness,ARCHIVE
class H626ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive=json.loads(Path(ARCHIVE).read_text())
    def test_complete_archive(self):
        c=check(self.archive)
        self.assertEqual([c[n]["games"] for n in (4,5,6)],[300]*3)
    def test_adversarial_tampering(self):
        a=copy.deepcopy(self.archive)
        b=a["entries"][0]["source_data"]
        s=b["flags_hex"]["champion"]
        b["flags_hex"]["champion"]=("00" if s[:2]=="01" else "01")+s[2:]
        with self.assertRaises(AssertionError):check(a)
    def test_reconstructed_source_original_witnesses(self):
        for n,seed in [(5,20630050053),(5,20630150083),
                       (6,20630060009)]:
            x=verify_original_witness(n,seed)
            self.assertEqual(x["n"],n)
            self.assertFalse(x["challenger_won"])
if __name__=="__main__":unittest.main()
