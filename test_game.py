import unittest
from random import Random
from collections import Counter
from game import deal, play, lowest, lowest_useful

class GameTests(unittest.TestCase):
    def test_deal(self):
        hands = deal(4, Random(2))
        self.assertEqual(Counter(x for h in hands for x in h), Counter({i:3 for i in range(1,11)}))
        self.assertEqual(sorted(map(len,hands)), [7,7,8,8])

    def test_collision_discards_both(self):
        hands = [[1,2,3,4,5,6,7,8,9,10] for _ in range(3)]
        won, hist = play(hands, lowest, trace=True)
        self.assertFalse(won)
        self.assertTrue(all(before == 1 and after == 1 for before, _, after in hist))

    def test_count_consecutive_only(self):
        hands = [[1,4,5,6,7,8,9,10,2,3], [2,4,5,6,7,8,9,10,1,3], [3,4,5,6,7,8,9,10,1,2]]
        def first(hand, target, history, player, rng): return hand[0]
        won, hist = play(hands, first, trace=True)
        self.assertEqual(hist[0][2], 4)

    def test_reproducibility(self):
        hands = deal(5, Random(42))
        self.assertEqual(play(hands, lowest_useful), play(hands, lowest_useful))

if __name__ == '__main__': unittest.main()
