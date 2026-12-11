"""Independent H510 one-rank temporal swap skeptical tests."""
import unittest
from h510_monopoly_exchange_lemma import frontier,exchange,exhaustive_mask_proof

class H510Tests(unittest.TestCase):
    def test_exhaustive_seven_rounds(self):
        result=exhaustive_mask_proof(7)
        self.assertEqual(result["regressions"],0)
        self.assertGreater(result["checked"],100000)
        self.assertGreater(result["strictly_more_progress"],0)

    def test_baseline_win_preserved(self):
        original=[set(),{8,9,10}]
        before,after=exchange(8,original,1)
        self.assertEqual(before,11)
        self.assertEqual(after,11)

    def test_earlier_move_can_help(self):
        original=[{9,10},{8}]
        before,after=exchange(8,original,1)
        self.assertEqual(before,9)
        self.assertEqual(after,11)

    def test_exposes_invalid_private_monopoly(self):
        with self.assertRaises(ValueError):
            exchange(8,[{8},{8}],1)
        with self.assertRaises(ValueError):
            exchange(8,[set(),{9}],1)
        with self.assertRaises(ValueError):
            exchange(9,[set(),{9}],2)

    def test_repeated_future_undercount_is_irrelevant(self):
        original=[{10}, {8}, {9}, {10}]
        before,after=exchange(8,original,1)
        self.assertLessEqual(before,after)

if __name__=="__main__":
    unittest.main()
