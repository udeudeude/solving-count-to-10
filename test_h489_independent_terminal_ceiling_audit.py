"""Skeptical physical, independent weighted-split and corruption tests for H489."""
import copy
import unittest
from itertools import combinations, product
from collections import Counter
from math import comb
from h489_independent_terminal_ceiling_audit import (
    load_records, audit, independent_terminal10_formula, independent_public_cut,
    original_hand_redeal, independently_simulate, STARTS)


def physical_four_oracle(hands):
    found=False
    for x in product(*(sorted(set(h)) for h in hands)):
        found |= (Counter(x)[10]==1)
    return found


def physical_two_round_oracle(hands):
    for x in product(*(sorted(set(h)) for h in hands)):
        if Counter(x)[10]==1:
            return True
        rest=[list(h) for h in hands]
        for h,v in zip(rest,x):
            h.remove(v)
        if Counter(h[0] for h in rest)[10]==1:
            return True
    return False


class H489Checks(unittest.TestCase):
    def test_four_every_original_rank10_allocation_up_to_three(self):
        seat=[0,0,1,1,2,3]
        expected=(0,6,14,12)
        for m in range(4):
            wins=0
            for xs in combinations(range(6),m):
                hands=[[10 if slot in xs else 1 for slot in (0,1)],
                       [10 if slot in xs else 2 for slot in (2,3)],
                       [10 if 4 in xs else 3],[10 if 5 in xs else 4]]
                a=independent_terminal10_formula(hands,4)
                b=physical_four_oracle(hands)
                self.assertEqual(a,b)
                wins+=int(a)
            self.assertEqual(wins,expected[m])

    def test_five_six_all_two_card_rank10_classes(self):
        for n in (5,6):
            for c in product(range(3),repeat=n):
                if sum(c)>3: continue
                hands=[[10]*x+[1]*(2-x) for x in c]
                self.assertEqual(independent_terminal10_formula(hands,n),
                                 physical_two_round_oracle(hands))
                self.assertEqual(independent_terminal10_formula(hands,n),
                                 sum(c)>0)

    def test_public_only_history_and_original_dealer(self):
        for n in (5,6):
            self.assertEqual(independent_public_cut(n,tuple()),
                             frozenset(range(n//2)))
            for s in range(n):
                prior=((1,((s,10),),1),)
                group=independent_public_cut(n,prior)
                self.assertTrue(0 in group)
                self.assertTrue(group.issubset(set(range(n))))
        for n in (4,5,6):
            a=original_hand_redeal(n,STARTS[n][0])
            b=original_hand_redeal(n,STARTS[n][0])
            self.assertEqual(a,b)
            self.assertEqual(Counter(v for h in a for v in h),
                             Counter({v:3 for v in range(1,11)}))

    def test_source_archive_original_smoke(self):
        records=load_records()
        for record in records:
            r=audit(record,limit=2)
            self.assertEqual(r["verified"],2)

    def test_independent_archive_tamper(self):
        for record in load_records()[:3]:
            corrupt=copy.deepcopy(record)
            first=bytearray.fromhex(corrupt["flags_hex"]["champion"])
            first[0]^=1
            corrupt["flags_hex"]["champion"]=first.hex()
            corrupt["wins"]["champion"]+= 1 if first[0] else -1
            with self.assertRaises(AssertionError):
                audit(corrupt,limit=1)


if __name__=="__main__":
    unittest.main()
