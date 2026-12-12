"""H560 skeptical tests: physical hands, phase quotas, true game replay, concentrated deals."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from h560_six_universal_flow import original_deal, open_hands_winning_schedule


class H560UniversalSix(unittest.TestCase):
    @staticmethod
    def check_schedule(hands):
        rows = open_hands_winning_schedule(hands)
        assert len(rows) == 5
        assert all(len(row) == 6 for row in rows)
        assert all(Counter(rows[t])[2 * t + 1] == 1
                   and Counter(rows[t])[2 * t + 2] == 1
                   for t in range(5))
        for player in range(6):
            assert Counter(row[player] for row in rows) == Counter(hands[player])
        assert all(max(Counter(row).values()) == 1 for row in rows)

        def oracle_policy(hand, target, history, player, rng):
            choice = rows[len(history)][player]
            assert choice in hand
            return choice

        assert play(hands, oracle_policy, Random(0), cards_per_turn=1)
        return rows

    def test_extreme_concentration(self):
        hands = [
            [1, 1, 1, 2, 2], [2, 3, 3, 3, 4],
            [4, 4, 5, 5, 5], [6, 6, 6, 7, 7],
            [7, 8, 8, 8, 9], [9, 9, 10, 10, 10],
        ]
        self.check_schedule(hands)
        # Reverse the seats and reverse rank labels independently.
        self.check_schedule([list(map(lambda v: 11-v, hand))
                             for hand in hands[::-1]])

    def test_offline_matches_engine_deal(self):
        for seed in range(20410960001, 20410960201):
            self.assertEqual(original_deal(seed), deal(6, Random(seed)))
            self.check_schedule(original_deal(seed))

    def test_fresh_original_deals(self):
        for seed in range(20601211000, 20601213000):
            self.check_schedule(original_deal(seed))

    def test_near_miss_invalid_input(self):
        hands = original_deal(42)
        hands[0][0] = 11
        with self.assertRaises(AssertionError):
            open_hands_winning_schedule(hands)


if __name__ == "__main__":
    unittest.main()
