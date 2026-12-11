"""Archive corruption and own-card/real-deck skeptical tests for H518."""
import copy
import json
import unittest
from collections import Counter
from random import Random
from game import deal
from h518_independent_h516_opening_audit import (
    ARCHIVE,MODES,METRICS,choose,physical,verify)

class H518Tests(unittest.TestCase):
    def test_six_blocks_and_own_cards(self):
        cohorts=json.loads(ARCHIVE.read_text())["cohorts"]
        self.assertEqual(sorted((c["players"],c["start"]) for c in cohorts),[
            (4,20409940000),(4,20409941000),(5,20409950000),
            (5,20409951000),(6,20409960000),(6,20409961000)])
        for n in (4,5,6):
            for seed in range(20409990000+n*100,20409990004+n*100):
                hands=deal(n,Random(seed))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                for m in MODES:
                    moves=choose(hands,n,seed,m)
                    self.assertEqual(tuple(s for s,_ in moves),tuple(range(n)))
                    self.assertTrue(all(v in hands[s] for s,v in moves))
                    self.assertEqual(set(physical(hands,moves)),set(METRICS))

    def test_archived_bit_and_summary_tamper_both_fail(self):
        cohort=json.loads(ARCHIVE.read_text())["cohorts"][0]
        self.assertTrue(verify(cohort,2)["all_exact_source_bits_match"])
        bad=copy.deepcopy(cohort)
        hx=bytearray.fromhex(bad["flags_hex"]["champion"]["through_two"])
        hx[0]^=1
        bad["flags_hex"]["champion"]["through_two"]=hx.hex()
        with self.assertRaises(AssertionError):
            verify(bad,1)
        bad=copy.deepcopy(cohort)
        bad["first_row_metrics"]["rank12_low"]["through_two"]+=1
        with self.assertRaises(AssertionError):
            verify(bad,500)

    def test_invalid_three_and_fake_card(self):
        with self.assertRaises(ValueError):
            choose([[1,2]]*3,3,1,"champion")
        with self.assertRaises(AssertionError):
            physical(deal(4,Random(9)),tuple((i,11) for i in range(4)))

if __name__=="__main__":
    unittest.main()
