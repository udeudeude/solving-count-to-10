"""Independently rederive H382 original per-deal flags; test tamper rejection."""
import copy
import json
import unittest
from h382_independent_archive_audit import ARCHIVE,verify


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(ARCHIVE.read_text(encoding="utf-8"))

    def test_exact_original_source_pool(self):
        p=verify(self.data)
        self.assertEqual((p["4"]["champion_wins"],
                          p["5"]["champion_wins"],
                          p["6"]["champion_wins"]),(442,292,138))
        for n in "456":
            for mode in ("saturation","doom","both"):
                a=p[n]["policies"][mode]
                self.assertEqual(a["paired_vs_champion"]["rescues"],0)
                self.assertEqual(a["paired_vs_champion"]["regressions"],0)
                self.assertEqual(a["wins"],p[n]["champion_wins"])

    def test_tamper_single_original_result_detected(self):
        d=copy.deepcopy(self.data)
        rec=d["raw_original_stdout_records"][0]
        raw=json.loads(rec["stdout_json"])
        s=raw["policies"]["both"]["flags_hex"]
        raw["policies"]["both"]["flags_hex"]=("01" if s[:2]=="00" else "00")+s[2:]
        rec["stdout_json"]=json.dumps(raw)
        with self.assertRaises(ValueError):
            verify(d)

    def test_tamper_source_or_count_detected(self):
        d=copy.deepcopy(self.data)
        d["raw_original_stdout_records"][0]["start"]+=1
        with self.assertRaises(ValueError):
            verify(d)
        d=copy.deepcopy(self.data)
        d["independent_pooled_original_statistics"]["5"]["policies"]["both"]["wins"]+=1
        with self.assertRaises(ValueError):
            verify(d)

if __name__=="__main__":
    unittest.main()
