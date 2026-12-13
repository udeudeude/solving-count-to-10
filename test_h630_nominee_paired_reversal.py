"""H630 independent exact coincidence and all-pairs first-change theorem."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from h630_nominee_paired_reversal import CAP,SECOND,study,nominate,direct_slots,closed_form

class H630Tests(unittest.TestCase):
    def test_exact_all_counts(self):
        for n in (4,5,6):
            r=study(n)
            x=r["paired"]
            self.assertEqual(sum(x.values()),4060)
            self.assertEqual(x["only_one"]+x["only_two"],
                             CAP[n][SECOND[n]]*comb(30-CAP[n][SECOND[n]],2))
            self.assertEqual(x["only_one"],closed_form(n)["only_one"])
            self.assertEqual(x["only_two"],closed_form(n)["only_two"])
    def test_pointwise_flip_if_and_only_if_added_seat_singleton(self):
        for n in (4,5,6):
            slot=[i for i,cap in enumerate(CAP[n]) for _ in range(cap)]
            j=SECOND[n]
            flips=0
            for subset in combinations(range(30),3):
                ownership=Counter(slot[k] for k in subset)
                count=[ownership[k] for k in range(n)]
                a=nominate(count,{0})
                b=nominate(count,{0,j})
                self.assertEqual(a!=b,count[j]==1,(n,count,a,b))
                flips+=a!=b
            self.assertEqual(flips,CAP[n][j]*comb(30-CAP[n][j],2))
    def test_real_original_deal_coverage(self):
        from game import deal
        from random import Random
        for n in (4,5,6):
            for seed in range(200):
                hands=deal(n,Random(24306000000+n*1000+seed))
                self.assertEqual(tuple(map(len,hands)),CAP[n])
                count=[h.count(1) for h in hands]
                self.assertEqual(sum(count),3)
                self.assertEqual(
                    nominate(count,{0})!=nominate(count,{0,SECOND[n]}),
                    count[SECOND[n]]==1)

if __name__=="__main__":unittest.main()
