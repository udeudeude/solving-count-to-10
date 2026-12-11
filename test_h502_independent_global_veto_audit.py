"""Second-source H502 corruption and exact paired audit tests."""
import unittest,copy
from h502_independent_global_veto_audit import validate,paired_p
from h501_global_private_veto import BLOCKS,MODES


def synthetic():
    return {"experiment":"H501","players":4,"start":BLOCKS[4][0],
            "games":300,"original_deal_replayed":True,
            "flags_hex":{m:"00"*300 for m in MODES},
            "wins":{m:0 for m in MODES},
            "against_champion":{m:{"rescues":0,"regressions":0,"net":0,
                "paired_two_sided_p":1.0} for m in MODES[1:]},
            "changes":{m:{} for m in MODES[1:]},
            "fallback":{m:{} for m in MODES[1:]},"observed":{}}


class H502Tests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(set(validate(synthetic())),set(MODES))
    def test_corruptions(self):
        for variant in ("byte","wins","p","count"):
            b=copy.deepcopy(synthetic())
            if variant=="byte":
                b["flags_hex"]["champion"]="03"+b["flags_hex"]["champion"][2:]
            elif variant=="wins":b["wins"]["champion"]=1
            elif variant=="p":
                b["against_champion"]["earliest_prerequisite"]["paired_two_sided_p"]=0.5
            else:b["changes"]["earliest_prerequisite"]["total"]=5
            with self.assertRaises((AssertionError,ValueError)):
                validate(b)
    def test_exact_pair(self):
        self.assertEqual(paired_p(0,0),1)
        self.assertEqual(paired_p(0,7),1/64)
        self.assertEqual(paired_p(3,1),0.625)


if __name__=="__main__":unittest.main()
