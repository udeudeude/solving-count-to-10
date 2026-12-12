"""H565 skeptical original-deck audit: independently enumerate all 512 rank cuts."""
from collections import Counter
from itertools import permutations
from random import Random
import unittest

from game import deal
from h564_sharp_horizon_witness import clustered_deal
from h565_chronological_hall_lower_bound import minimum_hall_rounds, study


def independently_matchable(hands, lo, hi):
    n = len(hands)
    ranks = tuple(range(lo, hi + 1))
    if len(ranks) > n:
        return False
    for seats in permutations(range(n), len(ranks)):
        if all(r in hands[s] for r, s in zip(ranks, seats)):
            return True
    return False


def brute_minimum_blocks(hands):
    best = 11
    for cutmask in range(1 << 9):
        blocks = []
        start = 1
        for rank in range(1, 10):
            if cutmask & (1 << (rank - 1)):
                blocks.append((start, rank))
                start = rank + 1
        blocks.append((start, 10))
        if len(blocks) >= best:
            continue
        if all(independently_matchable(hands, a, b) for a, b in blocks):
            best = len(blocks)
    return best


class H565ExactHallTests(unittest.TestCase):
    def test_clustered_sharp_lower_bounds(self):
        for n, expected in ((4, 7), (5, 6), (6, 5)):
            hands = clustered_deal(n)
            result = minimum_hall_rounds(hands)
            self.assertEqual(result["hall_lower_bound"], expected)
            self.assertEqual(result["legal_full_rounds"], expected)
            self.assertFalse(result["impossible_certificate"])
            self.assertEqual(brute_minimum_blocks(hands), expected)

    def test_new_random_original_deals_independent_bruteforce(self):
        for n in (4, 5, 6):
            for i in range(12):
                hands = deal(n, Random(20418300000 + n * 1000 + i))
                calculated = minimum_hall_rounds(hands)
                self.assertEqual(calculated["hall_lower_bound"],
                                 brute_minimum_blocks(hands))
                self.assertFalse(calculated["impossible_certificate"])
                self.assertEqual(
                    sum(b - a + 1 for a, b in calculated["one_minimal_block_partition"]),
                    10)

    def test_physical_card_validation(self):
        hands = deal(4, Random(8))
        hands[0][0] = 11
        with self.assertRaises(AssertionError):
            minimum_hall_rounds(hands)

    def test_frozen_short_study(self):
        for n in (4, 5, 6):
            result = study(n, games=12)
            self.assertEqual(result["games_checked"], 12)
            self.assertEqual(sum(result["hall_rounds_distribution"].values()), 12)
            self.assertFalse(result["new_proven_impossible_deal"])


if __name__ == "__main__":
    unittest.main()
