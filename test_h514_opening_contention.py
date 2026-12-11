"""H514 skeptical first-round-only original gameplay checks."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from h514_opening_contention import (
    BLOCKS,MODES,paired_p,owner_class,choose_open,
    independent_open_score,trial)
from h513_private_contention_thinning import closed_form_best


class H514Tests(unittest.TestCase):
    def test_three_exact_owner_classes(self):
        self.assertEqual(owner_class(((1,1,1,3), (3,), (4,), (6,))),"monopoly")
        self.assertEqual(owner_class(((1,1,2), (1,3), (4,), (6,))),"pair")
        self.assertEqual(owner_class(((1,2), (1,3), (1,4), (6,))),"triple")
        with self.assertRaises(AssertionError):
            owner_class(((1,2),(3,4),(5,6),(7,8)))

    def test_opening_choices_owned_only_and_paired_target(self):
        for n in (4,5,6):
            for seed in range(20409780000,20409780005):
                hands=deal(n,Random(seed))
                best=closed_form_best(n)
                for mode in MODES:
                    choices=choose_open(hands,n,seed,mode,best)
                    self.assertEqual(len(choices),n)
                    self.assertTrue(all(v in hands[p] for p,v in choices))
                    score=independent_open_score(hands,choices)
                    self.assertEqual(score["rank1_singleton"],
                                     int(sum(v==1 for p,v in choices)==1))
                    self.assertGreaterEqual(score["target_after"],1)
                    self.assertLessEqual(score["target_after"],n+2)
                    if mode=="always_offer":
                        self.assertEqual(score["rank1_copies_played"],
                                         sum(1 in h for h in hands))

    def test_original_engine_independent_first_row_replay(self):
        for n in (4,5,6):
            seed=20409820000+n
            hands=deal(n,Random(seed))
            best=closed_form_best(n)
            for mode in MODES:
                choices=choose_open(hands,n,seed,mode,best)
                def fixed(hand,target,history,seat,rng):
                    if len(history)==0:
                        return dict(choices)[seat]
                    return min(hand)
                won,history=play(hands,fixed,Random(3),trace=True)
                self.assertEqual(history[0][0],1)
                self.assertEqual(history[0][1],choices)
                self.assertEqual(history[0][2],
                                 independent_open_score(hands,choices)["target_after"])
                self.assertTrue(won or len(history)==(7 if n==4 else 30//n))

    def test_frozen_small_original(self):
        for n in (4,5,6):
            z=trial(n,BLOCKS[n][0],2)
            self.assertEqual(z["games"],2)
            for m in MODES:
                self.assertEqual(z["counted_first_rank"][m],
                                 sum(bytes.fromhex(z["flags_hex"][m])))
            self.assertEqual(sum(z["rank1_multiplicity_class"].values()),2)

    def test_stat_and_seed_safety(self):
        self.assertEqual(paired_p(0,10),1/512)
        self.assertEqual(paired_p(1,1),1.)
        with self.assertRaises(ValueError):
            trial(4,BLOCKS[4][0]+1,2)
        with self.assertRaises(ValueError):
            trial(3,100,2)


if __name__=="__main__":
    unittest.main()
