"""H631 archive tampering skepticism, independent original physical checks."""
import copy,json,unittest
from h631_h629_source_archive_audit import PATH,verify
class SkepticalH629Archive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(PATH,"r",encoding="utf-8") as f:cls.data=json.load(f)
    def test_complete_original_source_and_paired(self):
        report=verify(self.data)
        self.assertEqual(report["pooled_wins"],
                         {"H196":136,"H314_low":146,"H348_conserve":133,"H629":141})
        self.assertEqual(report["paired_H629_vs"]["H196"]["rescues"],62)
        self.assertEqual(report["paired_H629_vs"]["H196"]["regressions"],57)
    def test_detect_altered_victory_count(self):
        bad=copy.deepcopy(self.data)
        bad["blocks"][0]["wins"]["H629"]+=1
        with self.assertRaises(AssertionError):verify(bad)
    def test_detect_corrupted_first_row_count(self):
        bad=copy.deepcopy(self.data)
        bad["blocks"][1]["stats"]["H629:nominee_3_changed"]+=1
        with self.assertRaises(AssertionError):verify(bad)
    def test_detect_corrupted_flag_stream(self):
        bad=copy.deepcopy(self.data)
        value=bad["blocks"][0]["flags_hex"]["H629"]
        bad["blocks"][0]["flags_hex"]["H629"]=("01" if value[:2]=="00" else "00")+value[2:]
        with self.assertRaises(AssertionError):verify(bad)
if __name__=="__main__":unittest.main()
