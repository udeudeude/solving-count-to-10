"""Independent exhaustive physical seat-slot checks and original game replay."""
import unittest
from fractions import Fraction
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h297_monopoly_opening_phase import (
    CAPACITIES,DENOMINATOR,subsets,predicted,independent_slots,optimal,verify)

class H297Skeptical(unittest.TestCase):
    def test_exhaustive_all_112_public_subset_configurations(self):
        self.assertEqual(DENOMINATOR,4060)
        self.assertEqual(sum(2**n for n in CAPACITIES),112)
        self.assertEqual(sum(4060*(2**n) for n in CAPACITIES),454720)
        for n in CAPACITIES:
            for A in subsets(n):
                self.assertEqual(predicted(n,A),independent_slots(n,A))

    def test_exact_certified_bonus_and_phase_boundaries(self):
        verify()
        for n in CAPACITIES:
            for A in subsets(n):
                k=sum(CAPACITIES[n][s] for s in A)
                original_silent=comb(30-k,3) if 30-k>=3 else 0
                outside_monopoly=sum(comb(sz,3) for s,sz in
                                     enumerate(CAPACITIES[n]) if s not in A)
                self.assertEqual(predicted(n,A)[2],original_silent-outside_monopoly)
        self.assertEqual(optimal(5,Fraction(10,23))[0],2116)
        self.assertEqual(optimal(6,Fraction(11,12))[0],1810)

    def test_original_one_card_physical_replay(self):
        for n in CAPACITIES:
            A=(0,) if n==4 else (0,1)
            for j in range(80):
                seed=2297000000+100*n+j
                hands=deal(n,Random(seed))
                self.assertEqual(tuple(map(len,hands)),CAPACITIES[n])
                def policy(hand,target,history,seat,rng):
                    if not history and 1 in hand and (seat in A or hand.count(1)==3):
                        return 1
                    alternate=[v for v in hand if v!=1]
                    return max(alternate) if alternate else max(hand)
                won,history=play(hands,policy,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                expected=sum(1 for s,h in enumerate(hands)
                             if 1 in h and (s in A or h.count(1)==3))
                self.assertEqual(sum(v==1 for s,v in history[0][1]),expected)
                self.assertEqual(independent_replay(hands,history)>10,won)
