"""Independent H263 untouched holdout protocol audit, no strategy tuning."""
import unittest
from h263_h262_untouched_holdout import (
    assert_source_frozen,independently_audit,cohort,STARTS,GAMES,FROZEN_SOURCE_BLOB)
from game import deal,play
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from random import Random


class H263HoldoutSkeptics(unittest.TestCase):
    def test_source_pin_exact(self):
        self.assertEqual(assert_source_frozen(),FROZEN_SOURCE_BLOB)
    def test_no_old_seeds_and_original_simulator(self):
        for start in STARTS:
            r=cohort(start,3)
            self.assertEqual(r["counts"]["games"],3)
        with self.assertRaises(ValueError):
            cohort(1801400000,3)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],GAMES+1)
    def test_independent_real_original_active_seats(self):
        seed=1813700000
        original=deal(4,Random(seed))
        for policy in (H220CoherentFour(),H262CoherentFour()):
            won,trace=play(original,policy,Random(seed+10_000_000),
                            cards_per_turn=1,trace=True)
            independently_audit(original,trace,won)


if __name__=="__main__":
    unittest.main()
