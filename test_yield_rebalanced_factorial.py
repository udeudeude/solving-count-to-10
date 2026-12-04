"""Checks that cross-book sacrifice is private, one-card, and reproducible."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from evolved_codebook import BookSix
from rebalanced_six import RebalancedSix
from target_yield_six import SacrificeTen
from yield_rebalanced_factorial import (
    YieldWithOpening, policies, weighted_effect)


class YieldFactorialTests(unittest.TestCase):
    def test_book_wrapper_is_exactly_frozen_sacrifice_rule(self):
        a = YieldWithOpening(BookSix())
        b = SacrificeTen(6)
        for seed in range(232000,232080):
            hands = deal(6,Random(seed))
            self.assertEqual(play(hands,a,cards_per_turn=1,trace=True),
                             play(hands,b,cards_per_turn=1,trace=True))

    def test_rebalanced_only_changes_one_first_round_seat(self):
        base=RebalancedSix()
        new=YieldWithOpening(base)
        affected=0
        for seed in range(233000,233200):
            hands=deal(6,Random(seed))
            a,h0=play(hands,base,trace=True,cards_per_turn=1)
            b,h1=play(hands,new,trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,h0)>10,a)
            self.assertEqual(independent_replay(hands,h1)>10,b)
            self.assertEqual(dict(h0[0][1]).items() >= dict(h1[0][1]).items(),
                             h0[0][1]==h1[0][1])
            for player in range(1,6):
                self.assertEqual(dict(h0[0][1])[player],
                                 dict(h1[0][1])[player])
            if h0[0][1]!=h1[0][1]:
                affected+=1
                self.assertEqual(dict(h0[0][1])[0],1)
                self.assertEqual(dict(h1[0][1])[0],10)
                self.assertEqual(hands[0].count(1),1)
                self.assertIn(10,hands[0])
        self.assertGreater(affected,0)

    def test_four_comparators_are_distinct_and_legal(self):
        methods=policies()
        self.assertEqual(set(methods),
                         {"Book","BookYield","Rebalanced","RebalancedYield"})
        for seed in range(234000,234020):
            hands=deal(6,Random(seed))
            for name,policy in methods.items():
                success,history=play(hands,policy,cards_per_turn=1,trace=True)
                self.assertEqual(success,independent_replay(hands,history)>10)

    def test_effect_variance_and_interaction(self):
        self.assertEqual(weighted_effect([0,0,0])[0],0)
        self.assertEqual(weighted_effect([1,-1,0])[0],0)
        self.assertGreater(weighted_effect([1,-1,0])[1],0)


if __name__ == "__main__":
    unittest.main()
