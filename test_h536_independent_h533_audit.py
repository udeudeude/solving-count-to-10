"""H536 independent audit has deliberate source-bit tamper and original-deck tests."""
import copy
import json
import unittest
from h536_independent_h533_audit import ARCHIVE,STARTS,MODES,verify,physical_shuffle,original_two_rows,recompute_metrics


class H536Tests(unittest.TestCase):
    def test_independent_original_replay_all_counts(self):
        for n in (4,5,6):
            for start in STARTS[n]:
                out=verify(n,start,2)
                self.assertEqual(set(out),set(MODES))
                self.assertIn("second_progress",out["champion"])

    def test_detect_one_flipped_original_outcome_flag(self):
        source=json.loads(ARCHIVE.read_text(encoding="utf-8"))
        changed=copy.deepcopy(source)
        entry=next(c for c in changed["source_payloads"]
                   if c["players"]==6 and c["start"]==STARTS[6][0])
        key="second_progress"
        old=bytearray.fromhex(entry["flags_hex"]["champion"][key])
        old[0]=1-old[0]
        entry["flags_hex"]["champion"][key]=bytes(old).hex()
        with self.assertRaises(AssertionError):
            verify(6,STARTS[6][0],1,changed)

    def test_detect_edited_provenance(self):
        source=json.loads(ARCHIVE.read_text(encoding="utf-8"))
        source["source_original_deals"]=2900
        with self.assertRaises(AssertionError):
            verify(4,STARTS[4][0],1,source)

    def test_strict_original_physical_and_frozen_inputs(self):
        for n in (4,5,6):
            hands=physical_shuffle(n,STARTS[n][0])
            self.assertEqual(sum(map(len,hands)),30)
            rows=original_two_rows(n,STARTS[n][0])
            self.assertEqual(rows["champion"][0],rows["cap2_duplicate"][0])
            for mode in MODES:
                self.assertIn("public_necessary_rank_death",
                              recompute_metrics(rows[mode]))
        with self.assertRaises(ValueError):
            verify(3,STARTS[4][0],1)


if __name__=="__main__":
    unittest.main()
