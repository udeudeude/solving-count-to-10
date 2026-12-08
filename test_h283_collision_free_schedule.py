"""Independent H283 skeptics: physical legality, no same-rank collisions, first 1."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h283_collision_free_schedule import (
    collision_free_certificate, evaluate_order, best_round_permutation,
    perfect_matching, SIZES,
)


class H283Tests(unittest.TestCase):
    def check_complete(self, hands):
        orders = collision_free_certificate(hands)
        self.assertEqual(tuple(map(len, orders)), tuple(map(len, hands)))
        self.assertEqual(1, sum(order[0] == 1 for order in orders))
        self.assertEqual(Counter(v for hand in orders for v in hand),
                         Counter({v: 3 for v in range(1, 11)}))
        for seat in range(len(hands)):
            self.assertEqual(Counter(orders[seat]), Counter(hands[seat]))
        for t in range(max(map(len, hands))):
            played = [row[t] for row in orders if t < len(row)]
            self.assertEqual(len(played), len(set(played)))
            self.assertEqual(len(played),
                             sum(len(h) > t for h in hands))
        return orders

    def test_random_original_partition_1500_independent_checks(self):
        for n in (4, 5, 6):
            for k in range(500):
                hands = deal(n, Random(202628300+10000*n+k))
                orders = self.check_complete(hands)
                self.assertTrue(1 <= evaluate_order(orders) <= 11)

    def test_concentrated_extremal_deals(self):
        four = [[1,1,1,2,2,2,3,3], [3,4,4,4,5,5,5,6],
                [6,6,7,7,7,8,8], [8,9,9,9,10,10,10]]
        five = [[1,1,1,2,2,2], [3,3,3,4,4,4],
                [5,5,5,6,6,6], [7,7,7,8,8,8],
                [9,9,9,10,10,10]]
        six = [[1,1,1,2,2], [2,3,3,3,4], [4,4,5,5,5],
               [6,6,6,7,7], [7,8,8,8,9], [9,9,10,10,10]]
        for hands in (four, five, six):
            self.check_complete(hands)

    def test_original_engine_and_independent_replay(self):
        for players in (4,5,6):
            for k in range(35):
                hands = deal(players, Random(202628400+10000*players+k))
                order, expected, permutation = best_round_permutation(
                    self.check_complete(hands))
                def retrospective(hand, target, history, seat, rng):
                    # OFFLINE ONLY: full orders were computed from all hands.
                    return order[seat][len(history)]
                won, trace = play(hands, retrospective, Random(9),
                                  trace=True, cards_per_turn=1)
                self.assertEqual(won, expected == 11)
                self.assertEqual(trace[-1][2], expected)
                self.assertEqual(independent_replay(hands, trace), expected)
                self.assertTrue(all(len(moves) == len(set(s for s,v in moves))
                                    for before,moves,after in trace))

    def test_zero_collisions_does_not_ensure_win(self):
        hands = deal(6, Random(2026883000))
        schedule = self.check_complete(hands)
        self.assertLess(evaluate_order(schedule), 11)
        chosen, best_target, permutation = best_round_permutation(schedule)
        self.assertLess(best_target, 11)

    def test_reject_illegal_original_partition(self):
        for players in (4,5,6):
            hands = deal(players, Random(19))
            hands[0][0] = 99
            with self.assertRaises(ValueError):
                collision_free_certificate(hands)


if __name__ == "__main__":
    unittest.main()
