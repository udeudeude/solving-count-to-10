"""H533 skeptical legality, public-locality and champion counterfactual tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play,lowest
from h533_selective_second_round_thinning import (
    STARTS,MODES,local_thin,champion_two,candidate_two,trial)
from h529_second_round_multiplex import independent_verify


class H533Tests(unittest.TestCase):
    def test_public_seat_cap_and_private_filler(self):
        hist=((1,((0,1),(1,2),(2,8),(3,9),(4,5),(5,6)),3),)
        self.assertEqual(local_thin((1,3,7),3,hist,0,3,6,"cap2_obsolete"),1)
        self.assertEqual(local_thin((1,3,7),3,hist,3,3,6,"cap2_obsolete"),3)
        self.assertEqual(local_thin((1,3,7),3,hist,5,3,6,"cap3_duplicate"),3)
        self.assertEqual(local_thin((1,3,7),3,hist,5,3,6,"cap2_duplicate"),1)
        self.assertEqual(local_thin((1,3,7),3,hist,0,3,6,"cap2_stall_duplicate"),3)
        stalled=((1,((0,9),(1,2),(2,8),(3,9),(4,5),(5,6)),1),)
        self.assertEqual(local_thin((1,4,4),1,stalled,0,1,6,"cap2_duplicate"),4)
        self.assertEqual(local_thin((1,4,4),1,stalled,0,1,6,"cap2_obsolete"),1)

    def test_do_not_suppress_monopoly_or_certified_last_copy(self):
        history=((1,((0,1),(1,2),(2,3),(3,9),(4,3),(5,6)),3),)
        self.assertEqual(local_thin((1,3,7),3,history,0,3,6,"cap2_duplicate"),3)
        other=((1,((0,1),(1,2),(2,8),(3,9),(4,5),(5,6)),3),)
        self.assertEqual(local_thin((1,3,3),3,other,0,3,6,"cap2_duplicate"),3)

    def test_own_hand_only_function_does_not_need_other_current_actions(self):
        hist=((1,((0,1),(1,9),(2,8),(3,6)),2),)
        for mode in MODES:
            value=local_thin((1,2,2,8,8),2,hist,0,2,4,mode)
            self.assertIn(value,(1,2,8))
            self.assertIn(value,(1,2,8))
        with self.assertRaises(ValueError):
            local_thin((1,2),2,hist,0,5,4,"cap2_duplicate")

    def test_original_matched_champion_first_and_physical_second(self):
        for n in (4,5,6):
            seed=20411500000+n
            original=deal(n,Random(seed))
            base=champion_two(original,n,seed)
            assert base
            for mode in MODES:
                alt,cards=candidate_two(original,n,seed,base[0],mode)
                self.assertEqual(alt[0],base[0])
                if mode=="champion":
                    self.assertEqual(alt,base)
                    self.assertEqual(cards,0)
                independent_verify(original,alt,n)
                self.assertLessEqual(cards,n)

    def test_original_frozen_shards_and_four_round_limit(self):
        for n in (4,5,6):
            out=trial(n,STARTS[n][0],2)
            self.assertEqual(out["games"],2)
            self.assertTrue(out["champion_first_row_identical"])
            self.assertFalse(out["championship_holdouts_used"])
            for mode in MODES:
                for hexflags in out["flags_hex"][mode].values():
                    self.assertEqual(len(hexflags),4)
        four=deal(4,Random(31))
        won,hist=play(four,lowest,trace=True,cards_per_turn=1)
        self.assertFalse(won)
        self.assertEqual(len(hist),7)
        self.assertEqual(tuple(map(len,four)),(8,8,7,7))


if __name__=="__main__":
    unittest.main()
