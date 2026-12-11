"""H532 independent skeptical tamper and physical replay tests."""
import copy,unittest
from random import Random
from collections import Counter
import json
from h532_independent_second_round_audit import (
    STARTS,STORES,ARCHIVE,physical_deal,legal_private_card,
    independent_target,recompute,verify_shard)

class H532Tests(unittest.TestCase):
    def test_real_dealer_and_all_counts(self):
        for n in (4,5,6):
            for seed in range(10):
                h=physical_deal(n,20413000000+n*100+seed)
                self.assertEqual(Counter(v for hand in h for v in hand),
                                 Counter({r:3 for r in range(1,11)}))
                self.assertEqual(list(map(len,h)),
                                 [8,8,7,7] if n==4 else [30//n]*n)
                result=recompute(n,20413000000+n*100+seed)
                self.assertEqual(set(result),set(STORES))
                for score in result.values():
                    self.assertTrue(all(v in (0,1) for v in score.values()))
    def test_independent_simultaneous_counts(self):
        self.assertEqual(independent_target(1,((0,1),(1,2),(2,3),(3,4))),5)
        self.assertEqual(independent_target(1,((0,1),(1,1),(2,3),(3,4))),1)
        self.assertEqual(independent_target(8,((0,8),(1,9),(2,10),(3,1))),11)
    def test_private_priority_and_fallback(self):
        self.assertEqual(legal_private_card([3,4,5],3,0,(1,2,4,0)),3)
        self.assertEqual(legal_private_card([1,1,5],4,0,(0,0,0,0)),1)
        self.assertEqual(legal_private_card([6,9],4,0,(0,0,0,0)),9) # future>=7 only
        with self.assertRaises(ValueError):
            legal_private_card([],1,0,(0,0,0,0))
    def test_verified_original_replay_and_tamper_rejection(self):
        n=6;start=STARTS[n][0]
        archive=json.loads(ARCHIVE.read_text())
        verify_shard(n,start,2,archive)
        modified=copy.deepcopy(archive)
        shard=next(q for q in modified["original_cohorts"]
                   if q["players"]==n and q["start"]==start)
        original=shard["flags_hex"]["champion"]["second_progress"]
        raw=bytearray.fromhex(original)
        raw[0]^=1
        shard["flags_hex"]["champion"]["second_progress"]=raw.hex()
        with self.assertRaises(AssertionError):
            verify_shard(n,start,2,modified)
        altered=copy.deepcopy(archive)
        altered["source_original_game_rows"]=3001
        with self.assertRaises(AssertionError):
            verify_shard(n,start,2,altered)
    def test_rejects_improper_replayed_source_shards(self):
        with self.assertRaises(ValueError):
            verify_shard(3,STARTS[4][0],2)
        with self.assertRaises(ValueError):
            verify_shard(4,STARTS[4][0],501)

if __name__=="__main__":
    unittest.main()
