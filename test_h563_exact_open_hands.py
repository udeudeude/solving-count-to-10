"""H563 tests: external game-engine replay of independent exact integer schedules."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from h563_exact_open_hands import clustered, exact_schedule


class ExactOriginalOpenHandsTests(unittest.TestCase):
    def replay(self, hands, rainbow=True, timeout=12):
        n = len(hands)
        result = exact_schedule(hands, rainbow=rainbow, time_limit=timeout)
        self.assertIsNotNone(result["schedule"], msg=result)
        self.assertEqual(result["end_target"], 11)
        rows = result["schedule"]
        self.assertEqual(len(rows), 7 if n == 4 else 30 // n)
        for row in rows:
            self.assertEqual(len(row), n)
            if rainbow:
                self.assertEqual(len(set(row)), n)
        def oracle(hand, target, history, seat, rng):
            value = rows[len(history)][seat]
            self.assertIn(value, hand)
            return value
        won, history = play(hands, oracle, Random(0), trace=True)
        self.assertTrue(won)
        self.assertLessEqual(len(history), len(rows))
        return result

    def test_four_five_fixed_partition_misses_are_not_impossible_deals(self):
        # Five original hands where one arbitrarily selected rainbow coloring
        # missed rank 10 (or 9), but a newly chosen coloring can win.
        for n, seed in ((4, 20701241029), (4, 20701241188),
                        (4, 20701241408), (5, 20701251826),
                        (5, 20701252380)):
            self.replay(deal(n, Random(seed)), rainbow=True)

    def test_clustered_deals(self):
        for n in (4, 5, 6):
            self.replay(clustered(n), rainbow=True)

    def test_new_original_deals(self):
        for n in (4, 5, 6):
            for i in range(12 if n != 6 else 8):
                self.replay(deal(n, Random(20415990000 + n * 1000 + i)), rainbow=True)

    def test_allow_nonrainbow_schedule(self):
        for n in (4, 5):
            self.replay(deal(n, Random(20415992000 + n)), rainbow=False)

    def test_wrong_physical_deck_rejected(self):
        hands = deal(4, Random(7))
        hands[0][0] = 11
        with self.assertRaises(AssertionError):
            exact_schedule(hands)


if __name__ == "__main__":
    unittest.main()
