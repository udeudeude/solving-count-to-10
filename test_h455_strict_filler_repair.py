"""Skeptical charter-mismatch and physical original tests for H455."""
import unittest
from collections import Counter
from random import Random
from unittest.mock import patch

from game import deal, play
from final_round_reservation import independent_replay
from h450_public_filler_bank import H450Scarcity, STARTS as H450_STARTS
from h455_strict_filler_repair import H455Strict, STAGE, STARTS, ROUNDS
from standard_champions import champion_standard


class Constant:
    def __init__(self, rank):
        self.rank=rank

    def __call__(self, hand, target, history, seat, rng):
        return self.rank


class StrictTests(unittest.TestCase):
    def test_strict_guard_requires_incumbent_itself_obsolete(self):
        for n in (4,5,6):
            history = (("dummy",),)*STAGE[n]
            budget = dict(extinct=0,surplus=1,obsolete=1)
            with patch("h455_strict_filler_repair.public_budget",return_value=budget), \
                 patch("h455_strict_filler_repair.public_nominee",return_value=0):
                for mode in ("nominee","broadcast"):
                    args=((3,8,9),8,history,0,Random(0))
                    # The old policy has an obsolete card in the hand, but
                    # wrongly changes a future 9 to present target 8.
                    old = H450Scarcity(n,mode,reference=Constant(9))
                    with patch("h450_public_filler_bank.public_budget",return_value=budget), \
                         patch("h450_public_filler_bank.public_nominee",return_value=0):
                        self.assertEqual(old(*args),8)
                    self.assertEqual(H455Strict(n,mode,Constant(9))(*args),9)
                    self.assertEqual(H455Strict(n,mode,Constant(3))(*args),8)
                    self.assertEqual(H455Strict(n,mode,Constant(8))(*args),8)
                self.assertEqual(H455Strict(n,"nominee",Constant(3))(
                    (3,8,9),8,history,1,Random(0)),3)

    def test_seeds_are_fresh_and_do_not_overlap(self):
        sets=[set(range(s,s+300)) for values in STARTS.values() for s in values]
        self.assertEqual(len(sets),6)
        self.assertEqual(len(set.union(*sets)),1800)
        # H450's used sample remains separate.
        old=set()
        for blocks in H450_STARTS.values():
            for s in blocks:
                old.update(range(s,s+300))
        self.assertFalse(set.union(*sets)&old)

    def test_original_geometry_and_separate_full_replay(self):
        for n in (4,5,6):
            for seed in range(2):
                base=deal(n,Random(455000+n*50+seed))
                self.assertEqual(tuple(map(len,base)),
                    (8,8,7,7) if n==4 else (30//n,)*n)
                self.assertEqual(Counter(v for h in base for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,ref=play(base,champion_standard(n),Random(100000+seed),trace=True)
                for mode in ("nominee","broadcast"):
                    out,hist=play(base,H455Strict(n,mode),
                                  Random(100000+seed),trace=True)
                    self.assertEqual(out,independent_replay(base,hist)>10)
                    self.assertEqual(hist[:STAGE[n]],ref[:STAGE[n]])
                    self.assertTrue(out or len(hist)==ROUNDS[n])
                    if len(hist)>STAGE[n] and len(ref)>STAGE[n]:
                        row=dict(hist[STAGE[n]][1]); old=dict(ref[STAGE[n]][1])
                        t=ref[STAGE[n]][0]
                        for seat in range(n):
                            if row[seat]!=old[seat]:
                                self.assertEqual(row[seat],t)
                                self.assertLess(old[seat],t)


if __name__ == "__main__":
    unittest.main()
