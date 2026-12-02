"""Targeted tests for private certificates and skeptical replay."""
from random import Random
import unittest
from certified_policy import certified_values, two_certified_four
from certified_results import check_history
from game import deal, play

class Certificates(unittest.TestCase):
    def test_private_monopoly_two_copies_with_one_removed(self):
        public = ((1, ((0, 4), (1, 6)), 1),)
        self.assertIn(4, certified_values((1, 4, 4, 7), 1, public, horizon=4))

    def test_private_monopoly_three_copies(self):
        self.assertEqual(certified_values((1, 1, 1, 3), 1, ()), (1,))

    def test_private_monopoly_rejects_unseen_copy(self):
        public = ((1, ((1, 4), (2, 6)), 1),)
        self.assertNotIn(4, certified_values((1, 4, 7), 1, public, horizon=4))

    def test_respects_horizon(self):
        self.assertEqual(certified_values((1, 9, 9, 9), 1, (), horizon=4), ())

    def test_no_opponent_hands_observed(self):
        h=(1, 4, 4, 7, 9)
        public=((1, ((0, 4), (1, 6)), 1),)
        self.assertEqual(two_certified_four(h, 1, public, 1, Random(4)),
                         two_certified_four(h, 1, public, 1, Random(99)))

    def test_valid_two_distinct_throughout_game(self):
        for seed in range(300):
            hands=deal(3, Random(seed))
            won,hist=play(hands,two_certified_four,trace=True,cards_per_turn=2)
            self.assertEqual(won, check_history(hist))
            for before,moves,after in hist:
                for player in (0,1,2):
                    values=[v for p,v in moves if p==player]
                    self.assertEqual(len(values),len(set(values)))

    def test_safe_number_cannot_collide_by_counting(self):
        for seed in range(100):
            hands=deal(3,Random(seed))
            for owner in range(3):
                hand=hands[owner]
                for v in certified_values(hand, 1, (), horizon=10):
                    self.assertTrue(all(v not in h for p,h in enumerate(hands) if p!=owner))

if __name__=='__main__': unittest.main()
