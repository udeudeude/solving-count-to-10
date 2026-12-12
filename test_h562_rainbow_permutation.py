"""Independent H562 audit: physical deck, lower-bound flow, game replay and exhaustive ordering."""
from collections import Counter
from itertools import permutations
from random import Random
import unittest

from game import deal, play
from h562_rainbow_permutation import fair_rows, rainbow_row, best_order, replay_physical


def brute_target(rows):
    answer = 1
    for order in permutations(rows):
        target = 1
        for row in order:
            seen = Counter(row)
            while target <= 10 and seen[target] == 1:
                target += 1
        answer = max(answer, target)
        if answer == 11:
            break
    return answer


class RainbowOracleTests(unittest.TestCase):
    def verify(self, n, seed, exhaustive=False):
        initial = deal(n, Random(seed))
        rows, leftovers = fair_rows(initial)
        expected_count = 7 if n == 4 else 30 // n
        self.assertEqual(len(rows), expected_count)
        self.assertTrue(all(len(row) == n and len(set(row)) == n for row in rows))
        target, ordered = best_order(rows)
        self.assertEqual(target, replay_physical(initial, ordered, target, leftovers))
        if exhaustive:
            self.assertEqual(target, brute_target(rows))
        if target == 11:
            def policy(hand, current, history, seat, rng):
                return ordered[len(history)][seat]
            win, public = play(initial, policy, Random(0), trace=True)
            self.assertTrue(win)
            self.assertTrue(len(public) <= expected_count)
        return target

    def test_physical_100_per_count(self):
        for n in (4, 5, 6):
            for i in range(100):
                self.verify(n, 20415500000 + n * 10000 + i, exhaustive=(i < 8))

    def test_extreme_clustered_physical(self):
        for n in (4, 5, 6):
            cards = [r for r in range(1, 11) for _ in range(3)]
            size = (8, 8, 7, 7) if n == 4 else (30 // n,) * n
            hands = []
            index = 0
            for count in size:
                hands.append(cards[index:index + count])
                index += count
            rows, unused = fair_rows(hands)
            target, ordered = best_order(rows)
            self.assertEqual(target, replay_physical(hands, ordered, target, unused))
            self.assertEqual(len(rows), len(hands[0]) - (1 if n == 4 else 0))
            for row in rows:
                self.assertEqual(len(set(row)), n)

    def test_two_long_seats_and_no_eighth_four_row(self):
        hands = deal(4, Random(20415599999))
        rows, unused = fair_rows(hands)
        self.assertEqual(len(rows), 7)
        self.assertEqual(unused, (max(hands[0]), max(hands[1])))
        self.assertEqual(sum(len(row) for row in rows), 28)

    def test_frozen_short_cohort(self):
        from h562_rainbow_permutation import trial
        for n in (4, 5, 6):
            result = trial(n, games=4)
            self.assertEqual(result["games"], 4)
            self.assertEqual(len(bytes.fromhex(result["flags_hex"])), 4)
            self.assertEqual(sum(result["target_distribution"].values()), 4)


if __name__ == "__main__":
    unittest.main()
