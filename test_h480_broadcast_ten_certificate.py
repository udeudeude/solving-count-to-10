"""H480 independent 5/6 proof, 4 sharp counterexample, original copy cap."""
import unittest
from collections import Counter
from h480_broadcast_ten_certificate import (
    exhaustive_five_six, four_counterexample, synthetic_certificate,
    score_response_and_forced)


class H480CertificateTests(unittest.TestCase):
    def test_exhaustive_all_five_six_allocations(self):
        five=exhaustive_five_six(5)
        six=exhaustive_five_six(6)
        self.assertEqual(five["tested_allocation_classes"],20)
        self.assertEqual(six["tested_allocation_classes"],27)
        self.assertEqual(five["forced_final_success_classes"],4)
        self.assertEqual(six["forced_final_success_classes"],5)
        self.assertEqual(five["immediate_success_classes"],16)
        self.assertEqual(six["immediate_success_classes"],22)

    def test_doubleten_requires_one_final_survivor(self):
        for n in (5,6):
            pair=((10,1),(10,10))+((1,1),)*(n-2)
            success,chosen,forced=score_response_and_forced(
                n,pair,synthetic_certificate(n))
            self.assertTrue(success)
            self.assertEqual(Counter(chosen)[10],2)
            self.assertEqual(Counter(forced)[10],1)
            self.assertEqual(sum(Counter(h)[10] for h in pair),3)

    def test_four_has_no_forced_final_row(self):
        example=four_counterexample()
        self.assertFalse(example["immediate_victory"])
        self.assertEqual(Counter(example["response"])[10],2)


if __name__=="__main__":
    unittest.main()
