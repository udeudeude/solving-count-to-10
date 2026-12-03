"""Independent exact-oracle integration and regression tests."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
try:
    from omniscient_oracle import (independent_replay, omniscient_plan,
                                  shuffled_hands)
except ModuleNotFoundError as exc:
    if exc.name not in ('numpy', 'scipy'):
        raise
    omniscient_plan = None  # optional solver is tested in its dedicated workflow


@unittest.skipIf(omniscient_plan is None, 'optional numerical solver not installed')
class OmniscientOracleTests(unittest.TestCase):
    def test_legal_witness_for_all_standard_player_counts(self):
        for count in (4, 5, 6):
            for seed in range(99000000, 99000012):
                hands = shuffled_hands(count, seed)
                result, schedule = omniscient_plan(hands, time_limit=2)
                self.assertTrue(result, (count, seed, result))
                self.assertEqual(independent_replay(hands, schedule), 11)

                # Verification script only: this omniscient schedule is NOT
                # a permitted player policy. The engine is an external audit.
                def scripted(hand, target, history, player, rng):
                    r = len(history)
                    return schedule[r][player]
                won, events = play(hands, scripted, Random(0),
                                   trace=True, cards_per_turn=1)
                self.assertTrue(won)
                self.assertEqual(events[-1][2], 11)

    def test_concentrated_copy_hands(self):
        hands = [[1,1,1,2,2], [2,3,3,3,4], [4,4,5,5,5],
                 [6,6,6,7,7], [7,8,8,8,9], [9,9,10,10,10]]
        won, schedule = omniscient_plan(hands, time_limit=3)
        self.assertTrue(won)
        self.assertEqual(independent_replay(hands, schedule), 11)

    def test_bad_deal_and_corrupt_replay_rejected(self):
        with self.assertRaises(ValueError):
            omniscient_plan([[1]*10, [2]*10, [3]*10, []])
        hands = deal(6, Random(99000000))
        _, schedule = omniscient_plan(hands)
        damaged = [list(r) for r in schedule]
        damaged[0][0] = 99
        with self.assertRaises(AssertionError):
            independent_replay(hands, damaged)

    def test_unequal_hand_sizes_and_card_conservation(self):
        for players in (4, 5, 6):
            hands = shuffled_hands(players, 99000003)
            _, schedule = omniscient_plan(hands)
            self.assertEqual([len(r) for r in schedule],
                             [sum(len(h) > r for h in hands)
                              for r in range(max(map(len,hands)))])
            self.assertEqual(Counter(v for r in schedule for v in r),
                             Counter({v:3 for v in range(1,11)}))


if __name__ == '__main__':
    unittest.main()
