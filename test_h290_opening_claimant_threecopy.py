"""Independent H290 original STANDARD claimant-only first-round checks."""
import unittest
from fractions import Fraction
from math import comb
from random import Random
from game import deal,play
from h290_opening_claimant_threecopy import (
    SIZES,DEN,subsets,exact_counts,exhaustive_slots,optimal_for_penalty,verify
)

class H290Independent(unittest.TestCase):
    def test_all_public_seat_subsets_against_4060_physical_slots(self):
        self.assertEqual(DEN,4060)
        for n in (4,5,6):
            for a in subsets(n):
                self.assertEqual(exact_counts(n,a),exhaustive_slots(n,a))

    def test_exact_unconditional_best_and_penalty_thresholds(self):
        expected={4:(2520,(0,)),5:(2416,(0,1)),6:(2320,(0,1))}
        for n,(wins,a) in expected.items():
            value,owners=optimal_for_penalty(n,Fraction(0))
            self.assertEqual(value,wins)
            self.assertIn(a,owners)
        for n,cut in ((5,Fraction(95,207)),(6,Fraction(14,15))):
            left,_=optimal_for_penalty(n,cut-Fraction(1,10000))
            mid,co=optimal_for_penalty(n,cut)
            right,_=optimal_for_penalty(n,cut+Fraction(1,10000))
            self.assertIn((0,),co)
            self.assertIn((0,1),co)
            self.assertGreater(left,right)
            self.assertGreaterEqual(left,mid)
            self.assertGreaterEqual(mid,right)
        self.assertTrue(verify())

    def test_original_full_engine_one_card_legal_first_round(self):
        for n in (4,5,6):
            appointed=(0,) if n==4 else (0,1)
            for k in range(60):
                hands=deal(n,Random(2035900000+100*n+k))
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                def policy(hand,target,history,seat,rng):
                    if len(history)==0:
                        if seat in appointed and 1 in hand:return 1
                        non1=[v for v in hand if v!=1]
                        self.assertTrue(non1)
                        return min(non1)
                    return min(hand)
                _won,history=play(hands,policy,Random(0),trace=True,
                                   cards_per_turn=1)
                self.assertEqual(tuple(s for s,_ in history[0][1]),tuple(range(n)))
                expected=sum(1 in hands[s] for s in appointed)==1
                self.assertEqual(history[0][2]>1,expected)

if __name__=="__main__":
    unittest.main()
