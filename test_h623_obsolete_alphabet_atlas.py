"""Skeptical H623 mathematical and physical-disposal invariants."""
import unittest
from itertools import combinations
from math import comb
from h623_obsolete_alphabet_atlas import (
    exact_capacity,count_target,CAP,BLOCKS,GAMES,
)


class H623Tests(unittest.TestCase):
    def test_direct_hypergeometric_independent_formula(self):
        for m in (5,6,7,8):
            actual=exact_capacity(m,3)
            direct=sum(comb(3,x)*comb(3,y)*comb(24,m-x-y)
                       for x in range(1,4) for y in range(1,4)
                       if 0<=m-x-y<=24)
            self.assertEqual(actual["two_obsolete"],direct)
            self.assertEqual(actual["denominator"],comb(30,m))

    def test_reduced_physical_deck_bruteforce(self):
        physical=[0]*3+[1]*3+[2]*3
        for m in (1,2,3,4,5):
            count=sum(len({physical[i] for i in ids
                           if physical[i]<2})>=2
                      for ids in combinations(range(9),m))
            formula=(comb(9,m)-2*(comb(6,m) if m<=6 else 0)
                     +(comb(3,m) if m<=3 else 0))
            self.assertEqual(count,formula)

    def test_intersection_and_bounds(self):
        for m in (5,6,7,8):
            for t in range(1,11):
                x=exact_capacity(m,t)
                self.assertLessEqual(x["target_and_two_obsolete"],
                                     x["two_obsolete"])
                self.assertLessEqual(x["two_obsolete"],x["denominator"])
                if t<=2:
                    self.assertEqual(x["two_obsolete"],0)

    def test_obsolete_symbol_swap_conserves_count_under_collision(self):
        for target in range(3,11):
            v=target+1 if target<10 else 10
            row=((0,target),(1,v),(2,target-1),(3,target-2))
            count=count_target(target,row)
            for seat,alternative in ((2,target-2),(3,target-1)):
                swapped=tuple((s,alternative if s==seat else v)
                              for s,v in row)
                self.assertEqual(count_target(target,swapped),count)

    def test_registered_counts_and_distinct_development_samples(self):
        self.assertEqual(CAP,{4:7,5:6,6:5})
        seen=set()
        for n in CAP:
            for start in BLOCKS[n]:
                block=set(range(start,start+GAMES))
                self.assertFalse(seen&block)
                seen.update(block)


if __name__=="__main__":
    unittest.main()
