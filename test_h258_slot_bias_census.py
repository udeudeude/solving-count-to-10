"""Independent exact H258 unconditional slot census and original physical controls."""
import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from h258_slot_bias_census import (
    unconditioned_slot_lottery, classify_allocation, terminal_residual_hands,
    census, CAPACITY, STARTS, GAMES)


def independent_weighted_geometry(n, k):
    caps=CAPACITY[n]
    eligible=(0,1) if n==4 else tuple(range(n))
    subsets=tuple(combinations(eligible,k))
    numerator=Fraction(0)
    denominator=0
    distribution=Counter()
    for a in product(*(range(c+1) for c in caps)):
        if sum(a)!=2:continue
        weight=1
        for c,m in zip(caps,a):
            if m==0 or m==c:
                ways=1
            elif c==2 and m==1:
                ways=2
            else:
                raise AssertionError
            weight*=ways
        distribution[classify_allocation(n,a)]+=weight
        success=Fraction(0)
        for chosen in subsets:
            now=sum(m==2 or (m==1 and (caps[s]==1 or s in chosen))
                    for s,m in enumerate(a))
            success+=Fraction(now==1,len(subsets))
        numerator+=weight*success
        denominator+=weight
    return numerator/denominator,denominator,distribution


class H258Skeptics(unittest.TestCase):
    def test_independent_weighted_allocation_proof(self):
        expected={4:Fraction(2,3),5:Fraction(29,45),6:Fraction(7,11)}
        for n,k in ((4,1),(5,2),(6,3)):
            result=unconditioned_slot_lottery(n)
            p,total,classes=independent_weighted_geometry(n,k)
            self.assertEqual(p,expected[n])
            self.assertEqual(result["probability"],p)
            self.assertEqual(result["physical_pairs"],total)
            self.assertEqual(result["physical_class_counts"],dict(sorted(classes.items())))
        # Counterintuitive four-seat invariance: electing no long holder
        # or one long holder gives exactly the same UNCONDITIONED mean.
        self.assertEqual(unconditioned_slot_lottery(4,0)["probability"],Fraction(2,3))
        self.assertEqual(unconditioned_slot_lottery(4,1)["probability"],Fraction(2,3))
        self.assertEqual(unconditioned_slot_lottery(4,2)["probability"],Fraction(2,15))
        # Exactly one prior public ten is NOT an unconditioned slot draw.
        # All of these are diagnostic reference measures only, not posteriors.

    def test_allocation_validity_and_private_card_subtraction(self):
        self.assertEqual(classify_allocation(4,(0,0,1,1)),"both_short_forced")
        self.assertEqual(classify_allocation(4,(1,0,1,0)),"mixed_long_short")
        self.assertEqual(classify_allocation(4,(1,1,0,0)),"both_long")
        self.assertEqual(classify_allocation(5,(2,0,0,0,0)),"double_holder")
        with self.assertRaises(ValueError):
            classify_allocation(4,(2,0,1,0))
        hands=((1,10,10),(2,10),(3,4))
        prefix=((1,((0,1),(1,2),(2,3)),2),)
        self.assertEqual(terminal_residual_hands(hands,prefix),[[10,10],[10],[4]])
        self.assertEqual(hands,((1,10,10),(2,10),(3,4)))

    def test_frozen_seed_and_original_smoke(self):
        for n in (4,5,6):
            with self.assertRaises(ValueError):
                census(n,STARTS[n][0]+1,2)
            with self.assertRaises(ValueError):
                census(n,STARTS[n][0],GAMES[n]+1)
            out=census(n,STARTS[n][0],2)
            self.assertEqual(out["counts"]["games"],2)


if __name__=="__main__":
    unittest.main()
