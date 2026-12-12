"""Independently reconstructed H547 source-bit accounting."""
import json
import unittest
from pathlib import Path
from h547_first_row_survival_decomposition import summarize, STARTS

class H547Audit(unittest.TestCase):
    def test_all_1800_original_rows_and_exact_independent_bits(self):
        raw=json.loads(Path("H544_CAPTURED_H543_ORIGINAL_OPENINGS.json").read_text())
        self.assertEqual(len(raw["original_cohorts"]),6)
        for row in raw["original_cohorts"]:
            self.assertIn(row["start"],STARTS[row["n"]])
            self.assertEqual(row["games"],300)
            for m in ("champion","low_extinction"):
                for k in ("fatal_needed","through3","through4"):
                    h=row["flags_hex"][m][k]
                    self.assertEqual(len(h),600)
                    self.assertTrue(all(h[2*i:2*i+2] in ("00","01") for i in range(300)))
        result=summarize()
        self.assertEqual(sum(x["games"] for x in result["per_cohort"]),1800)
        combined=result["combined"]
        self.assertEqual(combined[6]["fatal_prevented"],68)
        self.assertEqual(combined[6]["fatal_introduced"],14)
        self.assertEqual(combined[6]["prevented_and_candidate_through3"],7)
        self.assertEqual(combined[6]["prevented_and_candidate_through4"],2)
        self.assertEqual(combined[6]["prevented_but_both_miss_through3"],60)
        self.assertEqual(combined[6]["through3_rescues"],86)
        self.assertEqual(combined[6]["through3_regressions"],67)
        self.assertEqual(combined[6]["through4_rescues"],48)
        self.assertEqual(combined[6]["through4_regressions"],37)
        self.assertEqual(combined[5]["fatal_prevented"],5)
        self.assertEqual(combined[5]["fatal_introduced"],1)
        self.assertEqual(combined[4]["fatal_prevented"],0)
        self.assertEqual(combined[4]["fatal_introduced"],0)

    def test_six_independent_block_direction(self):
        result=summarize()
        six=sorted((x for x in result["per_cohort"] if x["players"]==6),
                   key=lambda x:x["start"])
        self.assertEqual([x["stats"]["fatal_prevented"] for x in six],[35,33])
        self.assertEqual([x["stats"]["fatal_introduced"] for x in six],[7,7])
        self.assertEqual([x["stats"]["prevented_and_candidate_through3"] for x in six],[4,3])
        self.assertEqual([x["stats"]["prevented_but_both_miss_through3"] for x in six],[31,29])

if __name__=="__main__": unittest.main()
