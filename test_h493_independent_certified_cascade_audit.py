"""H493 second-source archive and original-card physical smoke tests."""
import unittest
from h493_independent_certified_cascade_audit import (
    skeptical,blocks,validate,independent_p)
from h453_independent_h450_audit import independent_deal,independent_game
from h492_certified_rank_cascade import CertifiedCascade,MODES
from standard_champions import champion_standard


class H493Tests(unittest.TestCase):
    def test_all_source_blocks_and_malicious_archive_mutations(self):
        skeptical()
        for b in blocks():
            f=validate(b)
            self.assertEqual(len(f["champion"]),300)

    def test_independent_original_physical_opening_smoke(self):
        for b in blocks():
            n,seed=b["players"],b["start"]
            hands=independent_deal(n,seed)
            flags=validate(b)
            for mode in MODES:
                p=(champion_standard(n) if mode=="champion"
                   else CertifiedCascade(n,mode))
                won,hist=independent_game(hands,p,seed)
                self.assertEqual(flags[mode][0],won)
                self.assertTrue(hist and len(hist)<=(7 if n==4 else 6 if n==5 else 5))

    def test_separate_pair_math(self):
        self.assertEqual(independent_p(0,0),1)
        self.assertEqual(independent_p(0,8),1/128)
        self.assertEqual(independent_p(3,1),0.625)


if __name__=="__main__":
    unittest.main()
