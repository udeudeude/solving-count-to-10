"""H467 independent skeptical checks: exact optimality and original-deck legality."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h467_exact_global_four import (
    H467ExactFour, exact_global_four, optimize_edges, STARTS, cohort)
from h384_early_slot_coherent_four import H384CoherentFour


class ExactGlobalFourTests(unittest.TestCase):
    def test_binary_global_against_separate_naive_full_bruteforce(self):
        rng=Random(46722)
        for _ in range(100):
            hands0=((1,2),(2,3),(4,4))
            hands1=((5,6),(6,7),(8,8))
            edges={}
            for a in hands0:
                for b in hands1:
                    edges[(a,b)]=tuple(rng.randrange(15) for _ in range(4))
            baseline={0:{h:h[0] for h in hands0},
                      1:{h:h[0] for h in hands1}}
            chosen,info=optimize_edges(hands0,hands1,edges,baseline)
            real_best=0
            for x0,x1,y0,y1 in product((0,1),repeat=4):
                a={hands0[0]:x0,hands0[1]:x1,hands0[2]:0}
                b={hands1[0]:y0,hands1[1]:y1,hands1[2]:0}
                score=sum(p[2*a[u]+b[v]] for (u,v),p in edges.items())
                real_best=max(real_best,score)
            attained=sum(p[2*u.index(chosen[0][u])+v.index(chosen[1][v])]
                         for (u,v),p in edges.items())
            self.assertEqual(info["global_best"],real_best)
            self.assertEqual(attained,real_best)
            self.assertGreaterEqual(info["global_best"],info["incumbent"])

    def test_no_invention_of_four_eighth_round_and_other_variants_unchanged(self):
        for players in (4,5,6):
            hands=deal(players,Random(467000+players))
            self.assertEqual(tuple(map(len,hands)),
                             (8,8,7,7) if players==4 else (30//players,)*players)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
        for seed in (467001,467002,467003,467004,467005):
            hands=deal(4,Random(seed))
            before,trace0=play(hands,H384CoherentFour("bayes"),Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            after,trace1=play(hands,H467ExactFour(),Random(seed+10_000_000),
                              trace=True,cards_per_turn=1)
            self.assertEqual(trace0[:6],trace1[:6])
            self.assertEqual(independent_replay(hands,trace0)>10,before)
            self.assertEqual(independent_replay(hands,trace1)>10,after)
            self.assertLessEqual(len(trace1),7)
            if len(trace0)==7:
                chosen,info=exact_global_four(trace0[:6])
                self.assertGreaterEqual(info["global_best"],info["incumbent"])
                self.assertEqual(set(chosen),(0,1))

    def test_two_new_frozen_development_starts(self):
        for start in STARTS:
            result=cohort(start,2)
            self.assertEqual(result["games"],2)
            self.assertEqual(result["players"],4)
            self.assertEqual(result["full_independent_physical_replay"],True)
            self.assertEqual(len(result["flags_hex"]["H467"]),4)


if __name__=="__main__":
    unittest.main()
