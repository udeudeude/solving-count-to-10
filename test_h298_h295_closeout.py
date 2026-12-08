"""Independent metadata-consistency and sign-test skeptical checks."""
import json
import unittest
from math import comb
from pathlib import Path
from h298_h295_closeout import analyze,paired_exact_p,SEEDS

class H298Skeptical(unittest.TestCase):
    def test_two_sided_exact(self):
        self.assertEqual(paired_exact_p(13,2),0.00738525390625)
        self.assertEqual(paired_exact_p(0,0),1)
        self.assertEqual(paired_exact_p(1,0),1)
        self.assertEqual(paired_exact_p(0,1),1)
        self.assertEqual(paired_exact_p(4,6),0.75390625)

    def test_frozen_h295_job_metadata(self):
        data=json.loads(Path(__file__).with_name("H295_COHORT_SUMMARIES.json").read_text())
        self.assertEqual(data["run_id"],48164148941)
        self.assertEqual(len({r["job_id"] for r in data["cohorts"]}),6)
        actual={(r["players"],r["start"]) for r in data["cohorts"]}
        self.assertEqual(actual,{(n,s) for n,ss in SEEDS.items() for s in ss})
        result=analyze(data)
        self.assertEqual(result[5]["matches"]["h292"]["gain_per_600"],11)
        self.assertEqual(result[6]["matches"]["champion"]["gain_per_600"],-102)
        self.assertEqual(result[4]["second_changed"],105)
        self.assertEqual(result[5]["second_changed"],83)
        self.assertEqual(result[6]["second_changed"],169)

if __name__=="__main__":unittest.main()
