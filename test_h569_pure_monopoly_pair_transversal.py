"""H569 skeptical independent actual game replay and complete 945 matching census."""
from collections import Counter
from itertools import permutations
from random import Random
import unittest

from game import play
from h569_pure_monopoly_pair_transversal import (
    census, independent_brute_boundaries, matchings, minimum_boundaries,
    physical_hands, winning_schedule,
)


def independently_replay(pairs, all_six):
    """Use the unmodified original physical game engine, not H569's counter."""
    hands = physical_hands(pairs)
    assert Counter(v for h in hands for v in h) == Counter(
        {v: 3 for v in range(1, 11)})
    rows = winning_schedule(pairs, use_all_six=all_six)["rows"]

    def oracle(hand, target, history, seat, rng):
        value = rows[len(history)][seat]
        assert value in hand
        return value

    won, history = play(hands, oracle, Random(0), trace=True,
                        cards_per_turn=1)
    assert won, (pairs, rows)
    assert 2 <= len(history) <= len(rows) <= 6
    assert all(len(plays) == 5 for _, plays, _ in history)
    assert all(len(set(value for _, value in plays)) == 5
               for _, plays, _ in history)
    return len(history)


class H569PureMonopolyPairs(unittest.TestCase):
    def test_all_945_pairings_replay_both_forms(self):
        result = census()
        self.assertEqual(result["minimum_rounds_distribution"],
                         {2: 120, 3: 528, 4: 264, 5: 32, 6: 1})
        self.assertEqual(result["labeled_seat_deals_by_permutation"], 113400)
        n = 0
        for pairs in matchings():
            n += 1
            optimal = winning_schedule(pairs)["minimum_rounds"]
            self.assertEqual(optimal,
                len(independent_brute_boundaries(pairs)) + 1)
            self.assertEqual(independently_replay(pairs, False), optimal)
            self.assertLessEqual(independently_replay(pairs, True), 6)
        self.assertEqual(n, 945)

    def test_all_120_seat_permutations_of_unique_six_round_worst_case(self):
        worst = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        for perm in permutations(worst):
            self.assertEqual(len(minimum_boundaries(perm)), 5)
            self.assertEqual(independently_replay(perm, False), 6)
            self.assertEqual(independently_replay(perm, True), 6)

    def test_rare_two_round_cross_matchings(self):
        cross = ((1, 6), (2, 7), (3, 8), (4, 9), (5, 10))
        self.assertEqual(independently_replay(cross, False), 2)
        self.assertEqual(winning_schedule(cross)["rows"],
                         ((1, 2, 3, 4, 5), (6, 7, 8, 9, 10)))

    def test_bad_physical_pairing_rejected(self):
        repeated = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 9))
        with self.assertRaises(AssertionError):
            physical_hands(repeated)


if __name__ == "__main__":
    unittest.main()
