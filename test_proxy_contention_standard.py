"""Independent exact H103 false-positive model and source-engine skepticism."""
import unittest
from itertools import product
from fractions import Fraction
from collections import Counter
from proxy_contention_standard import (
 proxy_contenders,proxy_labels,correct_singleton_probability,cohort)

class ProxyContentionTests(unittest.TestCase):
    def test_exact_false_positive_masks(self):
        for k in range(4):
            for m in range(4):
                for q in (Fraction(0),Fraction(1,5),Fraction(1,2),Fraction(1)):
                    brute=sum((q**sum(mask)*(1-q)**(k+m-sum(mask))
                        for mask in product((0,1),repeat=k+m)
                        if sum(mask[:k])==1 and sum(mask[k:])==0),Fraction(0))
                    self.assertEqual(brute,correct_singleton_probability(k,m,q))
    def test_false_positives_decrease_correct_singleton(self):
        for k in range(1,4):
            for m in range(3):
                self.assertGreaterEqual(
                    correct_singleton_probability(k,m,Fraction(1,2)),
                    correct_singleton_probability(k,m+1,Fraction(1,2)))
    def test_clean_proxy_labels(self):
        pre=((10,1),(10,2),(3,4),(5,6),(7,8))
        old=(1,2,3,5,7)
        self.assertEqual(proxy_contenders(pre,10,old,Counter()),(0,1))
        self.assertEqual(proxy_labels((0,1),{0:(10,),1:(10,)},10),
                         ((0,1),()))
    def test_false_positive_proxy(self):
        self.assertEqual(proxy_labels((0,1,2),{0:(10,),2:(9,)},10),
                         ((0,),(1,2)))
    def test_source_replay_all_variants(self):
        for n in (4,5,6):
            counts,_,_=cohort(n,821000000+1000*n,2,audit=2)
            self.assertEqual(counts["deals"],2)

if __name__=="__main__":unittest.main()
