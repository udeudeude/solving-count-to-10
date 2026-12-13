"""Skeptical H628 tests: physical deck, independent 4060-slot audit, exact maxima."""
import unittest
from collections import Counter
from math import comb
from random import Random
from game import deal
import h628_exact_rank_one_priority as x
EXPECTED={4:(3108,182,2646,2),5:(2836,100,2116,5),
          6:(2560,60,1810,21)}
class H628Tests(unittest.TestCase):
    def test_exhaustive_sharp_maxima(self):
        for n,(best,naive,designated,ties) in EXPECTED.items():
            with self.subTest(n=n):
                ans,solutions=x.maximize(n)
                self.assertEqual((ans,len(solutions)),(best,ties))
                self.assertEqual(x.score(n,(1<<n)-1,(1<<n)-1),naive)
                self.assertEqual(x.score(n,1,1),designated)
                self.assertEqual(x.slot_score(n,1,(1<<n)-1),best)
                self.assertLess(best,4060)
    def test_independent_physical_scores(self):
        for n in (4,5,6):
            self.assertEqual(sum(w for _,w in x.occupancies(n)),comb(30,3))
            self.assertEqual(len(x.occupancies(n)),comb(n+2,3))
            for a,b in ((0,0),(0,(1<<n)-1),(1,(1<<n)-1),((1<<n)-1,0)):
                self.assertEqual(x.score(n,a,b),x.slot_score(n,a,b))
    def test_real_one_card_actions(self):
        for n in (4,5,6):
            for seed in range(500):
                hands=deal(n,Random(20962000000+n*1000+seed))
                self.assertEqual(tuple(map(len,hands)),x.CAP[n])
                self.assertEqual(Counter(v for hand in hands for v in hand),
                                 Counter({k:3 for k in range(1,11)}))
                for singles,doubles in ((1,(1<<n)-1),(1,1),((1<<n)-1,(1<<n)-1)):
                    row=x.first_row(hands,singles,doubles)
                    self.assertTrue(all(v in hand for v,hand in zip(row,hands)))
                    self.assertEqual(row.count(1),
                        sum(x.emit(hand.count(1),i,singles,doubles)
                            for i,hand in enumerate(hands)))
    def test_private_count_certificate(self):
        for n in (4,5,6):
            for seat in range(n):
                for count in range(4):
                    self.assertEqual(x.emit(count,seat,1,(1<<n)-1),
                                     count>=2 or (count==1 and seat==0))
    def test_illegal_mask(self):
        for n in (4,5,6):
            with self.assertRaises(ValueError):x.score(n,1<<n,0)
            with self.assertRaises(ValueError):x.score(n,-1,0)
if __name__=="__main__":unittest.main()
