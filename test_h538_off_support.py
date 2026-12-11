"""H538 skeptical modified-history posterior and independent physical audits."""
import unittest
from random import Random
from game import deal,play
from h538_off_support import (MODES,STARTS,H538OffSupport,
                              supported_error,trial)
from h537_cascade_window import independent_replay

class H538Tests(unittest.TestCase):
    def test_only_allowed_model_support_errors(self):
        self.assertTrue(supported_error(AssertionError(
            ("H196 original physical prior missing own pair",4,(1,4)))))
        self.assertTrue(supported_error(AssertionError(
            ("incorrect original-deal-conditioned own support",0,(1,2)))))
        self.assertTrue(supported_error(AssertionError(
            ("real own hand missing from coherent posterior",0,(1,2)))))
        self.assertFalse(supported_error(AssertionError("unrelated broken assertion")))
    def test_original_4_5_6_seven_six_five_rounds(self):
        for n in (4,5,6):
            physical=deal(n,Random(68000+n))
            for mode in MODES:
                agent=H538OffSupport(n,mode)
                won,hist=play(physical,agent,Random(98600+n),trace=True)
                self.assertEqual(won,independent_replay(physical,hist,n)[0])
                self.assertTrue(won or len(hist)==(7 if n==4 else 30//n))
    def test_frozen_pair_each_and_exact_sham_identity(self):
        for n in (4,5,6):
            result=trial(n,STARTS[n][0],2)
            self.assertTrue(result["full_game"])
            self.assertTrue(result["patched_sham_identical_to_champion"])
            self.assertEqual(result["metrics"]["patched_sham"],
                             result["metrics"]["champion"])
            self.assertEqual(result["off_support_fallbacks"].get("patched_sham",0),0)
            self.assertFalse(not result["first_round_identical"])
            for key in result["flags_hex"]["champion"]:
                self.assertEqual(len(result["flags_hex"]["champion"][key]),4)
    def test_reject_bad_variants_and_seeds(self):
        with self.assertRaises(ValueError): H538OffSupport(3,"champion")
        with self.assertRaises(ValueError): H538OffSupport(4,"invented")
        with self.assertRaises(ValueError): trial(4,324,2)

if __name__=="__main__":
    unittest.main()
