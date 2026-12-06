"""H193 independent original-game source and exact pair optimization audit."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from game import deal,play
from h193_pair_signal import CAP,LEAD,worlds,exact,pair_opt

class H193Tests(unittest.TestCase):
    def test_one_card_original_engine_unequal_four(self):
        for n in (4,5,6):
            for seed in (1930000+n,1931000+n,1932000+n):
                hands=deal(n,Random(seed))
                self.assertEqual(tuple(map(len,hands)),CAP[n])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                def live(hand,target,history,seat,rng):
                    if target==1 and hand.count(1)>=2:return 1
                    if target==1 and hand.count(1)==1 and seat in LEAD[n]:return 1
                    return max(hand)
                _,trace=play(hands,live,Random(seed+10000),
                             trace=True,cards_per_turn=1)
                for r,(_t,moves,_a) in enumerate(trace):
                    expected=tuple(k for k in range(n) if r<CAP[n][k])
                    self.assertEqual(tuple(k for k,_v in moves),expected)

    def test_integer_mass_and_independent_h186_benchmark(self):
        for n,baseline in ((4,9090900),(5,8295300),(6,7488000)):
            self.assertEqual(sum(w for _,_,w in worlds(n)),
                             comb(30,3)*comb(27,3))
            self.assertEqual(exact(n,{}),baseline)

    def test_every_two_seat_full_contingent_codebook(self):
        for n in (4,5,6):
            base=exact(n,{})
            for i,j in combinations(range(n),2):
                (gain,a,b),ties=pair_opt(n,i,j)
                self.assertEqual(gain,0)
                self.assertEqual(exact(n,{i:a,j:b}),base)
                self.assertGreaterEqual(ties,1)
                # Independently enumerate weighted worlds for nontrivial
                # simultaneous masks, not relying on the pairwise polynomial.
                for m,k in ((0,0),(255,255),(170,85),(240,15),(13,27)):
                    self.assertGreaterEqual(gain,exact(n,{i:m,j:k})-base)

if __name__=="__main__":unittest.main()
