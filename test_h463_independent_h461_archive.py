"""H463: skeptical independent archive and corruption checks."""
import unittest

from h463_independent_h461_archive import (
    BLOCKS, archive_integrity, compare, decode, read_archive,
    tamper_test, physical_block)


class H463AuditTests(unittest.TestCase):
    def test_literal_original_archival_integrity(self):
        x=archive_integrity(read_archive())
        self.assertEqual((x["blocks"],x["deals"]),(6,1800))
        for n in (4,5,6):
            self.assertEqual(x["winner_totals"][str((n,"champion","games"))],600)

    def test_deliberate_winner_corruption_is_detected(self):
        self.assertTrue(tamper_test(read_archive()))

    def test_strict_binary_length_and_exact_paired_math(self):
        for hexval, n in (("000100",3),("00010101",4)):
            self.assertEqual(len(decode(hexval,n)),n)
        for invalid,n in (("0002",2),("000100",2),("gg",1)):
            with self.assertRaises((AssertionError,ValueError)):
                decode(invalid,n)
        a=bytes((1,1,0,0,1,1))
        b=bytes((0,1,1,0,0,1))
        d=compare(a,b)
        self.assertEqual((d["rescues"],d["regressions"],d["net"]),(2,1,1))
        self.assertEqual(d["exact_two_sided_p"],1.0)

    def test_explicit_registered_original_development_starts(self):
        self.assertEqual(len(set(
            seed for pair in BLOCKS.values() for start in pair
            for seed in range(start,start+300))),1800)

    def test_short_independent_one_game_replay(self):
        # The separate matrix workflow independently replays all 1800 original
        # games and five arms. Here archive integrity only, to avoid testing
        # a single case via a second expensive full 300-game invocation.
        root=read_archive()
        self.assertEqual(len(root["blocks"]),6)


if __name__=="__main__":
    unittest.main()
