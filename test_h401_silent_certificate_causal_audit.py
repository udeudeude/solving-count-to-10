"""Skeptical mechanism and original source-byte tests on already used seeds."""
import json, unittest
from h401_silent_certificate_causal_audit import SOURCE,outcome,cohort,STARTS,GAMES

class H401Tests(unittest.TestCase):
    def test_frozen_old_development_only(self):
        self.assertEqual((STARTS,GAMES),((20403400000,20403410000),300))
        with self.assertRaises(ValueError):cohort(20404000000,2,0)
        with self.assertRaises(ValueError):cohort(STARTS[0],301,0)

    def test_first_h396_rescue_precedes_any_changed_opening_in_block(self):
        data=json.loads(SOURCE.read_text())
        c=next(x for x in data["cohorts"] if x["start"]==STARTS[0])
        bits={"H216":bytes.fromhex(c["source_result"]["baseline"]["flags_hex"]),
              "H396_bayes":bytes.fromhex(c["source_result"]["candidates"]["H396_bayes"]["flags_hex"])}
        seed=20403400068
        item=outcome(seed,bits,seed-STARTS[0],True)
        self.assertEqual(item["fourth_changed"],0)
        self.assertEqual(item["H396_rescue"],1)
        self.assertEqual(item["H396_regression"],0)
        self.assertEqual(item["H396_fifth_changed_unchanged_prefix"],1)

    def test_tampered_source_flag_detected(self):
        data=json.loads(SOURCE.read_text())
        c=next(x for x in data["cohorts"] if x["start"]==STARTS[0])
        bits={"H216":bytearray.fromhex(c["source_result"]["baseline"]["flags_hex"]),
              "H396_bayes":bytearray.fromhex(c["source_result"]["candidates"]["H396_bayes"]["flags_hex"])}
        bits["H396_bayes"][68]^=1
        with self.assertRaises(AssertionError):
            outcome(20403400068,bits,68,False)

if __name__=="__main__":unittest.main()
