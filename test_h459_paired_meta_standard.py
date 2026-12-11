"""H459 exact arithmetic, disjoint original seeds and corruption tests."""
import unittest
from copy import deepcopy
from h459_paired_meta_standard import read_sources, analyze, exact_p


class MetaTests(unittest.TestCase):
    def test_binomial_exact(self):
        self.assertEqual(exact_p(0, 0), 1)
        self.assertEqual(exact_p(0, 1), 1)
        self.assertEqual(exact_p(0, 4), .125)
        self.assertEqual(exact_p(1, 13), 30/16384)

    def test_complete_3600_original_source_pairing(self):
        r = analyze(read_sources())
        self.assertEqual(r["source_deals"], 3600)
        expected = {
            4: (947, 935, 912, (1,13), (0,35)),
            5: (635, 631, 608, (0,4), (0,27)),
            6: (292, 292, 279, (3,3), (9,22)),
        }
        for n, (ref, nominee, broadcast, nr, br) in expected.items():
            a = r["results"][str(n)]
            self.assertEqual(a["nominee"]["champion_wins"], ref)
            self.assertEqual(a["nominee"]["challenger_wins"], nominee)
            self.assertEqual(a["broadcast"]["challenger_wins"], broadcast)
            self.assertEqual((a["nominee"]["rescues"],a["nominee"]["regressions"]), nr)
            self.assertEqual((a["broadcast"]["rescues"],a["broadcast"]["regressions"]), br)
            self.assertEqual(len(a["broadcast"]["blocks"]),4)

    def test_winner_byte_corruption_rejected(self):
        docs = deepcopy(read_sources())
        b = docs["H455"]["blocks"][0]
        raw=b["flags_hex"]["strict_broadcast"]
        b["flags_hex"]["strict_broadcast"] = ("00" if raw[:2]=="01" else "01") + raw[2:]
        with self.assertRaises(AssertionError):
            analyze(docs)

    def test_changed_bit_corruption_rejected(self):
        docs=deepcopy(read_sources())
        b=docs["H450"]["blocks"][0]
        b["flags_hex"]["broadcast_changed"] = "01"*300
        with self.assertRaises(AssertionError):
            analyze(docs)


if __name__ == "__main__":
    unittest.main()
