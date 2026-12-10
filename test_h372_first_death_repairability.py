"""Independent skeptical tests of H372 exact public/own-hand repair certificates."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h372_first_death_repairability import (
    independent_row, private_certified_filler, reconstruct_before_row,
    ROUNDS, EXPECTED_EARLY,
)


class H372SkepticalTests(unittest.TestCase):
    def test_singleton_future_obsolete_swap_exact_target_preservation(self):
        previous = Counter({8: 2})
        # Before target4, ranks4/5/6 count but lone eight is still required.
        moves = ((0, 8), (1, 4), (2, 5), (3, 6))
        self.assertEqual(independent_row(4, moves, previous), (7, (8,)))
        substitute = ((0, 3), (1, 4), (2, 5), (3, 6))
        self.assertEqual(independent_row(4, substitute, previous), (7, ()))
        self.assertTrue(private_certified_filler((8, 3), 4, previous, 3))

    def test_double_current_copy_collision_single_seat_repair(self):
        previous = Counter({1: 1})
        old = ((0, 1), (1, 1), (2, 2), (3, 4))
        new = ((0, 3), (1, 1), (2, 2), (3, 4))
        self.assertEqual(independent_row(1, old, previous), (1, (1,)))
        self.assertEqual(independent_row(1, new, previous), (5, ()))

    def test_redirected_fatal_rank_is_not_a_rescue(self):
        previous = Counter({8: 2, 9: 2})
        old = ((0, 8), (1, 1), (2, 2), (3, 3))
        redirected = ((0, 9), (1, 1), (2, 2), (3, 3))
        self.assertEqual(independent_row(1, old, previous), (4, (8,)))
        self.assertEqual(independent_row(1, redirected, previous), (4, (9,)))
        self.assertFalse(private_certified_filler((8, 9), 1, previous, 9))

    def test_certified_double_copy_private_invariant(self):
        # Exhaust physical partitions for the rank, including all possible
        # same-round play from OTHER hands. Two own copies + <=1 prior public
        # means the third (if any) cannot combine to exhaust the rank.
        for own in (2, 3):
            for public in (0, 1):
                if own + public > 3:
                    continue
                previous = Counter({8: public})
                self.assertTrue(private_certified_filler(
                    tuple([8] * own), 1, previous, 8))
                other_remaining = 3 - own - public
                for others_played in range(other_remaining + 1):
                    self.assertLess(public + 1 + others_played, 3)
        self.assertFalse(private_certified_filler((8,), 1, Counter({8: 2}), 8))
        self.assertFalse(private_certified_filler((8,), 1, Counter(), 8))

    def test_multiple_simultaneous_future_rank_deaths(self):
        previous = Counter({8: 2, 9: 2})
        row = ((0, 8), (1, 9), (2, 2), (3, 3))
        self.assertEqual(independent_row(1, row, previous), (1, (8, 9)))
        # One card changed cannot repair both distinct fatal ranks.
        self.assertEqual(independent_row(
            1, ((0, 7), (1, 9), (2, 2), (3, 3)), previous), (1, (9,)))

    def test_original_physical_rules_and_reconstruction(self):
        for players in (4, 5, 6):
            deal_hands = deal(players, Random(372000 + players))
            self.assertEqual(
                Counter(v for hand in deal_hands for v in hand),
                Counter({r: 3 for r in range(1, 11)}))
            self.assertEqual(sorted(map(len, deal_hands)),
                             [7, 7, 8, 8] if players == 4
                             else [30 // players] * players)
            won, trace = play(deal_hands, lambda h, t, hist, p, rng: min(h),
                              Random(372001 + players), trace=True)
            self.assertLessEqual(len(trace), ROUNDS[players])
            if not won:
                self.assertEqual(len(trace), ROUNDS[players])
            hands, counts = reconstruct_before_row(deal_hands, trace, len(trace))
            for r in range(1, 11):
                self.assertEqual(counts[r] +
                                 sum(hand.count(r) for hand in hands), 3)
            if players == 4 and not won:
                self.assertEqual(sorted(map(len, hands)), [0, 0, 1, 1])

    def test_frozen_cohorts_not_championship_holdouts(self):
        self.assertEqual(EXPECTED_EARLY, {
            4: (12, 12), 5: (24, 22), 6: (52, 57)})


if __name__ == "__main__":
    unittest.main()
