"""Skeptical H500 archive validator, independent of the H499 source trial."""
import copy
import unittest
from h500_independent_private_gate_audit import validate, paired_p
from h499_private_chain_gate import MODES, BLOCKS


def dummy():
    return {"experiment":"H499","players":5,"start":BLOCKS[5][0],
            "games":300,"original_deal_replayed":True,
            "flags_hex":{m:"00"*300 for m in MODES},
            "wins":{m:0 for m in MODES},
            "against_champion":{m:{"rescues":0,"regressions":0,
                "net":0,"paired_two_sided_p":1.0} for m in MODES[1:]},
            "changes":{m:{} for m in MODES[1:]},"observed":{}}


class TestH500(unittest.TestCase):
    def test_clean_literal_validator(self):
        self.assertEqual(set(validate(dummy())),set(MODES))
    def test_corruption_detection(self):
        for tag in ("byte","winner","p","change"):
            block=copy.deepcopy(dummy())
            if tag=="byte":
                block["flags_hex"]["champion"]="02"+block["flags_hex"]["champion"][2:]
            elif tag=="winner":block["wins"]["champion"]=1
            elif tag=="p":
                block["against_champion"]["double_cert_gap"]["paired_two_sided_p"]=0.9
            else:block["changes"]["double_cert_gap"]["total"]=1
            with self.assertRaises((AssertionError,ValueError)):
                validate(block)
    def test_paired_probability(self):
        self.assertEqual(paired_p(0,0),1)
        self.assertEqual(paired_p(0,7),1/64)
        self.assertEqual(paired_p(2,1),1)


if __name__=="__main__":unittest.main()
