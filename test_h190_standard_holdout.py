"""Skeptical independent H190 original-engine complete-game promotion test."""
import unittest
from math import comb
from random import Random
from game import deal,play
from h190_standard_holdout import cohort,challenger,exact_paired_two_sided
from standard_champions import champion_standard


class H190Tests(unittest.TestCase):
    def test_binomial_two_sided_symmetry(self):
        self.assertEqual(exact_paired_two_sided(0,0),1)
        self.assertEqual(exact_paired_two_sided(1,1),1)
        self.assertEqual(exact_paired_two_sided(2,0),.5)
        self.assertEqual(exact_paired_two_sided(0,4),.125)
        self.assertEqual(exact_paired_two_sided(3,5),exact_paired_two_sided(5,3))
        with self.assertRaises(ValueError): exact_paired_two_sided(-1,1)

    def test_original_game_nonmutation_and_legal_trace(self):
        for p in (4,5):
            pol=challenger(p)
            for seed in range(1010200000+p*1000,1010200010+p*1000):
                physical=deal(p,Random(seed))
                old=[list(hand) for hand in physical]
                won,trace=play(physical,pol,Random(seed+10000000),
                               cards_per_turn=1,trace=True)
                self.assertEqual(physical,old)
                self.assertTrue(all(len(moves)==p if i < 7 or p==5
                                    else len(moves) in (2,4)
                                    for i,(_t,moves,_a) in enumerate(trace)))

    def test_small_frozen_original_cohorts(self):
        for p in (4,5):
            paired,out=cohort(p,1010300000+p*1000,2,audit=2)
            self.assertEqual(len(out["champion"]),2)
            self.assertEqual(len(out["challenger"]),2)
            self.assertEqual(sum(out["challenger"])-sum(out["champion"]),
                             paired[0]-paired[1])

    def test_reject_three(self):
        with self.assertRaises(ValueError):challenger(3)
        with self.assertRaises(ValueError):cohort(6,0,2)


if __name__=='__main__':unittest.main()
