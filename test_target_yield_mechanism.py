"""Skeptical first-turn observational collision audit."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from target_yield_six import control, SacrificeTen
from target_yield_mechanism import first_actions, analyze


class YieldMechanismTests(unittest.TestCase):
    def test_private_policy_does_not_observe_opposing_deal(self):
        for n in (4,5,6):
            base=control(n)
            candidate=SacrificeTen(n)
            for seed in range(222200+n*100,222210+n*100):
                hands=deal(n,Random(seed))
                first=first_actions(base,hands)
                changed=tuple(candidate(tuple(h),1,(),p,Random(0))
                              for p,h in enumerate(hands))
                self.assertEqual(first[1:],changed[1:])
                if first[0]!=changed[0]:
                    self.assertEqual((first[0],changed[0]),(1,10))
                    self.assertEqual(hands[0].count(1),1)
                    self.assertIn(10,hands[0])

    def test_exact_K_uniqueness_for_all_player_counts(self):
        for n in (4,5,6):
            for K in range(n):
                old=Counter([1]+[1]*K+[10]*(n-1-K))
                new=Counter([10]+[1]*K+[10]*(n-1-K))
                self.assertEqual(old[1]==1,K==0)
                self.assertEqual(new[1]==1,K==1)

    def test_game_rule_and_counts_tally(self):
        for n in (4,5,6):
            results=analyze(n,223200+n*100,45,audit=8)
            self.assertGreaterEqual(results["qualified"],0)
            self.assertLessEqual(results["qualified"],45)
            self.assertEqual(sum(v for k,v in results.items()
                                 if k.startswith("K")),
                             results["qualified"])
            if n==4:
                self.assertEqual([len(h) for h in
                                  deal(n,Random(0))],[8,8,7,7])


if __name__=="__main__":
    unittest.main()
