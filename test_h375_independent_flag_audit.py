"""Independent source/pooled output and basic statistical skeptic for H375."""
import unittest
from h375_independent_flag_audit import audit, decode, exact_p, pair


class H375IndependentSourceTests(unittest.TestCase):
    def test_flags_and_paired_p(self):
        self.assertEqual(decode("01"*300), [1]*300)
        with self.assertRaises(AssertionError):
            decode("02"*300)
        self.assertEqual(exact_p(0, 0), 1)
        self.assertEqual(exact_p(1, 0), 1)
        self.assertEqual(exact_p(10, 0), 2/1024)
        a = pair([1, 1, 0, 0], [0, 0, 1, 0])
        self.assertEqual((a["rescues"], a["regressions"]), (2, 1))
        self.assertEqual(a["delta_pp"], 25)

    def test_all_original_source_and_pooled_flags(self):
        a = audit()
        self.assertEqual(a[4]["champion"], 459)
        self.assertEqual(a[5]["champion"], 293)
        self.assertEqual(a[6]["champion"], 161)
        self.assertEqual(a[4]["best_candidate"], (402, "reference_owned"))
        self.assertEqual(a[5]["best_candidate"], (187, "resource_reroute_owned"))
        self.assertEqual(a[6]["best_candidate"], (84, "reference_owned"))


if __name__ == "__main__":
    unittest.main()
