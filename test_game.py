import unittest
from random import Random
from collections import Counter
from game import (deal, play, lowest, lowest_useful, two_lowest,
                  two_random, two_frontier_and_highest, two_modulo,
                  two_time_division, two_time_division_singleton)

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

    def test_two_card_selection_distinct_and_attributable(self):
        hands = [[1,2,3,4,5,6,7,8,9,10] for _ in range(3)]
        won, history = play(hands, two_lowest, trace=True, cards_per_turn=2)
        self.assertFalse(won)
        self.assertEqual(history[0][1], ((0,1),(0,2),(1,1),(1,2),(2,1),(2,2)))
        self.assertEqual(len(history), 5)
        for _, choices, _ in history:
            for player in range(3):
                cards = [v for p, v in choices if p == player]
                self.assertEqual(len(cards), len(set(cards)))

    def test_two_card_collision_only_matching_numbers(self):
        hands = [[1,4,5,6,7,8,9,10,2,3],
                 [1,2,5,6,7,8,9,10,3,4],
                 [3,4,5,6,7,8,9,10,1,2]]
        def first_two(hand, target, history, player, rng):
            return tuple(dict.fromkeys(hand))[:2]
        _, hist = play(hands, first_two, trace=True, cards_per_turn=2)
        self.assertEqual(hist[0][1], ((0,1),(0,4),(1,1),(1,2),(2,3),(2,4)))
        self.assertEqual(hist[0][2], 1)

    def test_two_card_advance_multiple(self):
        hands = [[1,7,2,3,4,5,6,8,9,10],
                 [2,8,1,3,4,5,6,7,9,10],
                 [3,9,1,2,4,5,6,7,8,10]]
        def first_two(hand, target, history, player, rng): return tuple(hand[:2])
        _, hist = play(hands, first_two, trace=True, cards_per_turn=2)
        self.assertEqual(hist[0][2], 4)

    def test_invalid_same_player_duplicate_rejected(self):
        hands = deal(3, Random(42))
        def duplicate(hand, target, history, player, rng): return (hand[0], hand[0])
        with self.assertRaises(ValueError):
            play(hands, duplicate, cards_per_turn=2)

    def test_fallback_when_only_one_distinct_number_remains(self):
        hands = [[1,1,1,2,2,3,3,4,4,5],
                 [2,3,4,5,5,6,6,7,7,8],
                 [6,7,8,8,9,9,9,10,10,10]]
        self.assertEqual(Counter(x for h in hands for x in h),
                         Counter({i:3 for i in range(1,11)}))
        won, history = play(hands, two_lowest, trace=True, cards_per_turn=2)
        self.assertFalse(won)
        self.assertEqual(history[-1][1], ((2,10),))
        self.assertEqual(len(history), 6)

    def test_input_unchanged(self):
        hands = deal(3, Random(10))
        snapshot = [list(h) for h in hands]
        play(hands, two_lowest, cards_per_turn=2)
        self.assertEqual(hands, snapshot)

    def test_random_and_strange_policies_legal(self):
        for seed in range(25):
            hands = deal(3, Random(seed))
            for policy in (two_random, two_frontier_and_highest, two_modulo,
                           two_time_division, two_time_division_singleton):
                play(hands, policy, Random(seed+100), cards_per_turn=2)

    def test_time_division_owner_rotates_each_round(self):
        hand = (1,2,3,4,5,6)
        self.assertEqual(two_time_division(hand, 1, (), 0, Random(1)), (1,4))
        public = ((1, ((1,2),(2,3)), 1),)
        self.assertEqual(two_time_division(hand, 1, public, 0, Random(1)), (3,6))

    def test_public_singleton_can_be_claimed(self):
        public = ((1, ((1,1),(2,1)), 1),)
        hand = (1,3,6,9)
        self.assertEqual(two_time_division(hand, 1, public, 0, Random(1)), (3,6))
        self.assertEqual(two_time_division_singleton(hand, 1, public, 0, Random(1)), (1,3))
        self.assertEqual(two_time_division_singleton((3,6), 1, public, 0, Random(1)), (3,6))

    def test_policy_private_information_boundary(self):
        hands = deal(3, Random(14))
        observations = []
        def observer(hand, target, history, player, rng):
            observations.append((player, hand, history))
            return tuple(sorted(set(hand)))[:min(2,len(set(hand)))]
        play(hands, observer, cards_per_turn=2)
        for player, seen, history in observations[:3]:
            self.assertEqual(seen, tuple(hands[player]))
            self.assertEqual(history, ())


if __name__ == '__main__': unittest.main()
