"""Skeptical H506 tests, including exact rank-count reasoning and engine rules."""
import unittest
from collections import Counter
from itertools import product
from random import Random
from game import deal, play, lowest
from h506_target_monopoly import (target_monopoly, MonopolyTarget, BLOCKS,
                                  MODES, PHASE, LIMIT, trial, paired_p)


def rows(n, ranks):
    out = [(1, ((i%n, r),), 1) for i,r in enumerate(ranks)]
    return tuple(out)


class H506Tests(unittest.TestCase):
    def test_multiplicity_one_two_three(self):
        for n in (4,5,6):
            for own in (1,2,3):
                t=5
                history=rows(n, [5]*(3-own))
                hand=tuple([5]*own + [2,9])
                for mode in ("all_obsolete","all_any"):
                    chosen, cert=target_monopoly(mode,hand,t,history,2,n)
                    self.assertEqual(chosen,t)
                    self.assertEqual((cert["owned"],cert["public"]),(own,3-own))
                self.assertEqual(target_monopoly(
                    "all_any",hand,t,history,9,n)[0],5)
                self.assertEqual(target_monopoly(
                    "terminal_any",hand,t,history,9,n)[0],9)
                # A strictly ordinary rank singleton with another unknown
                # unplayed copy does not constitute a certificate.
                if own < 3:
                    previous=rows(n, [5]*max(0,2-own))
                    self.assertEqual(target_monopoly(
                        "all_any",hand,t,previous,9,n)[0],9)

    def test_terminal_gate_and_obsolete_gate(self):
        for n in (4,5,6):
            h=rows(n, [5,5]) + rows(n, [1]*(PHASE[n]-2))
            self.assertEqual(len(h),PHASE[n])
            self.assertEqual(target_monopoly(
                "terminal_obsolete",(2,5),5,h,2,n)[0],5)
            self.assertEqual(target_monopoly(
                "terminal_obsolete",(2,5,9),5,h,9,n)[0],9)
            self.assertEqual(target_monopoly(
                "terminal_any",(2,5,9),5,h,9,n)[0],5)
            self.assertEqual(target_monopoly(
                "terminal_any",(2,5),5,h[:-1],2,n)[0],2)

    def test_progress_proof_when_others_have_no_target(self):
        # Exhaustively choose all non-target cards of up to six other seats:
        # without the monopoly owner's target, no simultaneous row counts t.
        for n in (4,5,6):
            t=6
            for proposed in (1,7,9):
                for others in product((1,4,7,9), repeat=n-1):
                    before=Counter((proposed,)+others)
                    after=Counter((t,)+others)
                    self.assertNotEqual(before[t],1)
                    self.assertEqual(after[t],1)
                    self.assertEqual(1 if before[t]==1 else 0,0)
                    self.assertEqual(1 if after[t]==1 else 0,1)

    def test_physical_original_dealer_and_stop(self):
        for n in (4,5,6):
            hands=deal(n,Random(20409660000+n))
            self.assertEqual(list(map(len,hands)),
                             [8,8,7,7] if n==4 else [30//n]*n)
            won,hist=play(hands, lowest, Random(1234), trace=True)
            self.assertTrue(won or len(hist)==LIMIT[n])
            self.assertLessEqual(len(hist),LIMIT[n])
            self.assertTrue(all(len(row[1])==n for row in hist))

    def test_small_fresh_original_game_smoke(self):
        for n in (4,5,6):
            result=trial(n,BLOCKS[n][0],2)
            self.assertEqual(result["games"],2)
            for mode in MODES:
                self.assertEqual(sum(bytes.fromhex(result["flags_hex"][mode])),
                                 result["wins"][mode])

    def test_seed_and_mode_safety(self):
        self.assertEqual(len(set(s for pair in BLOCKS.values() for s in pair)),6)
        self.assertEqual(paired_p(0,8),1/128)
        self.assertEqual(paired_p(2,1),1)
        with self.assertRaises(ValueError):
            target_monopoly("all_any",(2,5),5,(),9,3)
        with self.assertRaises(ValueError):
            MonopolyTarget(3,"all_any")
        with self.assertRaises(ValueError):
            trial(4,BLOCKS[4][0]+1,2)


if __name__=="__main__":
    unittest.main()
