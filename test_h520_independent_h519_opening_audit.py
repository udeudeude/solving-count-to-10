"""H520 independent skeptical originality and archival tamper tests."""
import copy
import json
import unittest
from collections import Counter
from random import Random
from game import deal
from h520_independent_h519_opening_audit import (
    ARCHIVE,MODES,METRICS,independently_choose,physical,verify)

class TestH520(unittest.TestCase):
    def test_original_decks_own_hand_legal_and_shapes(self):
        a=json.loads(ARCHIVE.read_text())
        self.assertEqual(sorted((c["players"],c["start"]) for c in a["cohorts"]),[
            (4,20410040000),(4,20410041000),(5,20410050000),
            (5,20410051000),(6,20410060000),(6,20410061000)])
        for n in (4,5,6):
            for seed in range(20410090000+n*10,20410090004+n*10):
                hands=deal(n,Random(seed))
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({x:3 for x in range(1,11)}))
                for mode in MODES:
                    moves=independently_choose(hands,n,seed,mode)
                    self.assertTrue(all(x in hands[s] for s,x in moves))
                    self.assertEqual(tuple(s for s,_ in moves),
                                     tuple(range(n)))
                    actual,t=physical(hands,moves)
                    self.assertEqual(set(actual),set(METRICS))
                    self.assertTrue(all(v in (0,1) for v in actual.values()))
                    self.assertTrue(1<=t<=11)

    def test_corrupt_one_bit_and_one_summary(self):
        a=json.loads(ARCHIVE.read_text())
        cohort=a["cohorts"][0]
        self.assertTrue(verify(cohort,2)["every_source_flag_reproduced"])
        altered=copy.deepcopy(cohort)
        raw=bytearray.fromhex(altered["flags_hex"]["tri_heavy"]["through_three"])
        raw[0]^=1
        altered["flags_hex"]["tri_heavy"]["through_three"]=raw.hex()
        with self.assertRaises(AssertionError):
            verify(altered,1)
        altered=copy.deepcopy(cohort)
        altered["metrics"]["tri_heavy"]["public_necessary_rank_death"]+=1
        with self.assertRaises(AssertionError):
            verify(altered,cohort["games"])

    def test_phantom_card_rejected(self):
        hands=deal(4,Random(9))
        with self.assertRaises(AssertionError):
            physical(hands,tuple((s,11) for s in range(4)))
        with self.assertRaises(ValueError):
            independently_choose([[1,2]]*3,3,1,"tri_heavy")

if __name__=="__main__":
    unittest.main()
