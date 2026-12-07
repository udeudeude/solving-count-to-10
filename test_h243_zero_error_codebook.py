"""Skeptical exact rank-codebook proofs; not real-game win-rate claims."""
import unittest
from h243_zero_error_codebook import best_codebook,all_codebooks,certify_triangle_obstruction

class CodebookTests(unittest.TestCase):
    def test_triangle_impossible_with_any_two_color_rank_code(self):
        self.assertEqual(certify_triangle_obstruction()["supported"],2)
        cases=list(all_codebooks(((2,4),(4,6),(2,6))))
        self.assertEqual(len(cases),8)
        self.assertFalse(any(all(flags) for _labels,flags in cases))
    def test_h242_single_support_pairs_are_possible(self):
        for pair in ((5,7),(2,7),(3,4)):
            r=best_codebook((pair,))
            self.assertEqual((r["supported"],r["total"]),(1,1))
    def test_odd_cycle_vs_even_cycle(self):
        odd=((1,2),(2,3),(3,1))
        even=((1,2),(2,3),(3,4),(4,1))
        self.assertFalse(best_codebook(odd)["all_supported"])
        self.assertTrue(best_codebook(even)["all_supported"])
    def test_nonempty_physical_rank_supports_required(self):
        for supports in ((),((),),((0,2),),((11,2),)):
            with self.assertRaises(ValueError):
                best_codebook(supports)

if __name__=="__main__":unittest.main()
