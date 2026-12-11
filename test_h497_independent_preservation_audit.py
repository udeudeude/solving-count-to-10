"""H497 skeptical archive checks written independently of H495 source trials."""
import copy
import unittest

from h497_independent_preservation_audit import validate, paired_p
from h495_preserve_last_copy import MODES, BLOCKS


def synthetic_block():
    return {
        "experiment":"H495","players":4,"start":BLOCKS[4][0],
        "games":300,"original_deal_replayed":True,
        "flags_hex":{k:"00"*300 for k in MODES},
        "wins":{k:0 for k in MODES},
        "against_champion":{k:{
            "net":0,"rescues":0,"regressions":0,"paired_two_sided_p":1.0}
            for k in MODES[1:]},
        "changes":{k:{} for k in MODES[1:]},
        "observed":{}
    }


class H497AuditTests(unittest.TestCase):
    def test_literal_archive_validator_accepts_clean_data(self):
        result=validate(synthetic_block())
        self.assertEqual(set(result),set(MODES))
        self.assertTrue(all(len(x)==300 for x in result.values()))

    def test_archive_tampering_is_rejected(self):
        for variant in ("illegal_byte","wrong_sum","wrong_pair","wrong_change"):
            bad=copy.deepcopy(synthetic_block())
            if variant=="illegal_byte":
                bad["flags_hex"]["champion"]="02"+bad["flags_hex"]["champion"][2:]
            if variant=="wrong_sum":
                bad["wins"]["champion"]=1
            if variant=="wrong_pair":
                bad["against_champion"]["last_copy"]["paired_two_sided_p"]=0.25
            if variant=="wrong_change":
                bad["changes"]["last_copy"]["total"]=1
            with self.assertRaises((AssertionError,ValueError)):
                validate(bad)

    def test_exact_paired_probability(self):
        self.assertEqual(paired_p(0,0),1.0)
        self.assertEqual(paired_p(0,8),1/128)
        self.assertEqual(paired_p(2,1),1.0)


if __name__=="__main__":
    unittest.main()
