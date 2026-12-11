"""H529 own-card legality and physical-prefix skeptical checks."""
import unittest
from random import Random
from game import deal,play,lowest
from h529_second_round_multiplex import (
    STARTS,MODES,champion_two_rounds,candidate_two_rows,independent_verify,
    pick_rank,resolve,trial)

class H529Tests(unittest.TestCase):
    def test_private_target_relative_roles(self):
        self.assertEqual(pick_rank((4,4,7),4,0,(1,2,4,0)),4)
        self.assertEqual(pick_rank((6,7,9),4,0,(1,2,4,0)),7)
        self.assertEqual(pick_rank((1,1,6),4,0,(1,2,4,0)),1)
        self.assertEqual(pick_rank((5,7,9),10,0,(1,2,4,0)),5)
        self.assertEqual(resolve(1,((0,1),(1,2),(2,3),(3,9))),4)
        self.assertEqual(resolve(1,((0,1),(1,1),(2,3),(3,9))),1)
        with self.assertRaises(ValueError):
            pick_rank((),4,0,(1,2,4,0))
    def test_same_champion_first_row_and_real_card_accounting(self):
        for n in (4,5,6):
            for seed in range(6):
                original_seed=20411900000+n*1000+seed
                hands=deal(n,Random(original_seed))
                baseline=champion_two_rounds(hands,n,original_seed)
                independent_verify(hands,baseline,n)
                for mode in MODES[1:]:
                    alt=candidate_two_rows(hands,n,baseline[0],mode)
                    self.assertEqual(alt[0],baseline[0])
                    independent_verify(hands,alt,n)
                    self.assertEqual(len(alt),len(baseline))
    def test_four_real_seven_round_limit_and_paired_flags(self):
        hands=deal(4,Random(9))
        won,hist=play(hands,lowest,cards_per_turn=1,trace=True)
        self.assertFalse(won)
        self.assertEqual(len(hist),7)
        out=trial(4,STARTS[4][0],2)
        self.assertEqual(out["games"],2)
        self.assertTrue(out["first_row_champion_identical_all_arms"])
        self.assertEqual(set(out["metrics"]),set(MODES))
        for mode,flags in out["flags_hex"].items():
            self.assertTrue(all(len(v)==4 for v in flags.values()))
    def test_rejects_nonphysical_or_nonattributed_row(self):
        hands=deal(5,Random(27))
        with self.assertRaises(AssertionError):
            independent_verify(hands,((1,tuple((s,11) for s in range(5)),1),),5)

if __name__=="__main__":
    unittest.main()
