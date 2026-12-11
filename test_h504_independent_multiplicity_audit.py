"""H504 independent archive and tamper tests, not original H503 trials."""
import unittest,copy
from h504_independent_multiplicity_audit import validate,paired_p
from h503_private_multiplicity_veto import BLOCKS,MODES


def clean():
    return {"experiment":"H503","players":6,"start":BLOCKS[6][0],
            "games":300,"original_deal_replayed":True,
            "flags_hex":{m:"00"*300 for m in MODES},
            "wins":{m:0 for m in MODES},
            "against_champion":{m:{"rescues":0,"regressions":0,
                "net":0,"paired_two_sided_p":1.0} for m in MODES[1:]},
            "changes":{m:{} for m in MODES[1:]},
            "fallback":{m:{} for m in MODES[1:]},"observed":{}}


class AuditTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(set(validate(clean())),set(MODES))
    def test_corruption(self):
        for mode in ("bad_byte","wrong_win","wrong_p","wrong_count"):
            b=copy.deepcopy(clean())
            if mode=="bad_byte":
                b["flags_hex"]["champion"]="02"+b["flags_hex"]["champion"][2:]
            elif mode=="wrong_win":b["wins"]["champion"]=1
            elif mode=="wrong_p":
                b["against_champion"]["private_min"]["paired_two_sided_p"]=0.8
            else:b["changes"]["private_min"]["total"]=1
            with self.assertRaises((AssertionError,ValueError)):validate(b)
    def test_exact_probability(self):
        self.assertEqual(paired_p(0,0),1)
        self.assertEqual(paired_p(0,9),1/256)
        self.assertEqual(paired_p(2,1),1)


if __name__=="__main__":unittest.main()
