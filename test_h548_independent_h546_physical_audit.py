"""H548 skeptical archive and physical engine regression tests."""
import json
import unittest
from collections import Counter
from h548_independent_h546_physical_audit import (
    ARCHIVE, STARTS, original_physical_deal, physical_mirror,
    cohort, verify_archive_bits, skeptical_tampering,
)

class H548Tests(unittest.TestCase):
    def test_all_600_original_full_game_source_bytes(self):
        archive=json.loads(ARCHIVE.read_text())
        results=verify_archive_bits(archive)
        self.assertEqual(results["wins"],{"H196":156, "H546_weak":45,"H546":146})
        self.assertEqual((results["paired"]["H196"]["rescues"],
                          results["paired"]["H196"]["regressions"]),(103,113))
        self.assertEqual((results["paired"]["H546_weak"]["rescues"],
                          results["paired"]["H546_weak"]["regressions"]),(108,7))
        self.assertGreater(results["paired"]["H196"]["two_sided_exact_p"],0.0025)

    def test_new_physical_mirror_one_real_deal_each_block(self):
        a=json.loads(ARCHIVE.read_text())
        for start in STARTS:
            self.assertEqual(cohort(a,start,games=1)["games"],1)

    def test_original_thirty_card_physical_invariants(self):
        for seed in (20412160000,20412160001,20412161000):
            hands=original_physical_deal(seed)
            self.assertEqual([len(h) for h in hands],[5]*6)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))

    def test_single_mutation_detection_and_false_provenance(self):
        self.assertTrue(skeptical_tampering()["archive_skeptics_passed"])

if __name__=="__main__":
    unittest.main()
