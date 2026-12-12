"""H570 skeptical checks: unmodified original game replay, exact count, uniqueness."""
from collections import Counter
from itertools import permutations, product
from fractions import Fraction
from random import Random
import unittest

from game import play
from h569_pure_monopoly_pair_transversal import matchings
from h570_one_row_permutation_closure import (
    count_proved_deals, census_and_crosscheck, winning_permuted_schedule,
)


def independently_replay(cert):
    hands = cert["hands"]
    rows = cert["rows"]
    assert Counter(v for hand in hands for v in hand) == Counter(
        {r: 3 for r in range(1, 11)})
    assert tuple(map(len, hands)) == (6,) * 5

    def plan(hand, target, history, seat, rng):
        choice = rows[len(history)][seat]
        assert choice in hand
        return choice

    won, history = play(hands, plan, Random(0), trace=True,
                        cards_per_turn=1)
    assert won and 1 <= len(history) <= 6
    assert all(len(choices) == 5
               and len(set(v for _, v in choices)) == 5
               for before, choices, after in history)
    return len(history)


class H570OneRowPermutation(unittest.TestCase):
    def test_exact_probability_and_class_sizes(self):
        result = count_proved_deals()
        self.assertEqual(result["class_probability_exact"],
                         "1355/40430894504")
        self.assertEqual(result["physical_five_player_original_deals_proved_winnable"],
                         45943443000)
        self.assertEqual(
            [result["by_moved_seats"][k]["rank_hand_matrices"]
             for k in (0, 1, 2, 3, 4, 5)],
            [113400, 0, 4536000, 18144000, 81648000, 159667200])
        self.assertEqual(Fraction(result["class_probability_exact"]),
                         Fraction(1355, 40430894504))

    def test_source_120960_constructive_certificates(self):
        self.assertEqual(
            census_and_crosscheck()["distinct_constructive_test_descriptions"],
            120960)

    def test_original_engine_for_five_permutation_shapes_and_pairs(self):
        patterns = (
            (0, 1, 2, 3, 4),
            (1, 0, 2, 3, 4),
            (1, 2, 0, 3, 4),
            (1, 2, 3, 0, 4),
            (1, 2, 3, 4, 0),
        )
        for pairs in matchings():
            for selected in (tuple(a for a, b in pairs),
                             tuple(b for a, b in pairs)):
                for destination in patterns:
                    cert = winning_permuted_schedule(
                        pairs, selected, destination)
                    independently_replay(cert)

    def test_all_44_five_seat_derangements_and_all_rank_choices(self):
        pairs = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        derangements = [p for p in permutations(range(5))
                        if all(p[i] != i for i in range(5))]
        self.assertEqual(len(derangements), 44)
        seen_hands = set()
        for selected in product(*pairs):
            for p in derangements:
                cert = winning_permuted_schedule(pairs, selected, p)
                key = cert["hands"]
                self.assertNotIn(key, seen_hands)
                seen_hands.add(key)
                independently_replay(cert)
        self.assertEqual(len(seen_hands), 32 * 44)


if __name__ == "__main__":
    unittest.main()
