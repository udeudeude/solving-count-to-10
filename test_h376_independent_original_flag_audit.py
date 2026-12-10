"""H376 archival skeptical tests, independent from policy imports."""
import unittest
from h376_independent_original_flag_audit import audit, decode, pair, exact_p


class AuditTests(unittest.TestCase):
    def test_all_original_flags_and_exact_source_probabilities(self):
        rows=audit()
        self.assertEqual(set(rows),{4,5,6})
        self.assertEqual(rows[4]["champion"],449)
        self.assertEqual(rows[5]["champion"],316)
        self.assertEqual(rows[6]["champion"],143)

    def test_rejects_corrupted_physical_flags(self):
        with self.assertRaises(AssertionError):
            decode("02"*300)
        with self.assertRaises(AssertionError):
            decode("00"*299)

    def test_independent_small_exact_p(self):
        self.assertEqual(exact_p(7,0),0.015625)
        self.assertEqual(exact_p(0,0),1.0)
        self.assertEqual(pair([1,0,1,0],[0,1,1,0])["rescues"],1)


if __name__ == "__main__":
    unittest.main()
