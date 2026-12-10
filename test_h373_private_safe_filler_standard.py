"""Independent H373 skepticism: private multiplicity, target monopoly and game rules."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h150_fanout_prefix_ceiling import opening_only
from h373_private_safe_filler_standard import (
    H373Opening, safe_alternatives, choose_certified, CUT,
    ROUNDS, MODES,
)


def history_with_one_public(rank):
    # A synthetic legal-looking public action has one chosen rank. The other
    # three seat moves are different so rank multiplicity is unambiguous.
    rest = [v for v in range(1, 11) if v != rank][:3]
    return ((1, tuple(enumerate([rank] + rest)), 1),)


class H373Tests(unittest.TestCase):
    def test_target_double_copy_certificate_always_unique(self):
        history = (
            (1, ((0, 1), (1, 2), (2, 3), (3, 7)), 4),
            (4, ((0, 4), (1, 5), (2, 6), (3, 8)), 7),
        )
        self.assertEqual(choose_certified(
            (2, 7, 7, 9), 7, history, 9, "target_cert"), 7)
        # The 30-card deck has exactly three sevens: one publicly spent,
        # two in this hand. Zero remain in other private hands.
        self.assertEqual(3 - 1 - (7, 7, 9).count(7), 0)

    def test_private_two_copy_replacement_guarantees_safety(self):
        # In principle one other 5 may be played simultaneously, but that
        # exposes at most 2 copies in total if none were public.
        hist = ((1, ((0, 8), (1, 8), (2, 1), (3, 2)), 2),)
        own = (8, 5, 5, 9)
        self.assertIn(5, safe_alternatives(own, 2, hist, 8))
        self.assertEqual(choose_certified(own, 2, hist, 8, "cert_two"), 5)

    def test_near_budget_avoids_one_prior_public_not_yet_last(self):
        hist = ((1, ((0, 1), (1, 4), (2, 8), (3, 9)), 2),)
        hand = (4, 7, 7)
        self.assertEqual(choose_certified(
            hand, 2, hist, 4, "cert_two"), 4)
        self.assertEqual(choose_certified(
            hand, 2, hist, 4, "near_budget"), 7)

    def test_veto_never_blocks_current_target(self):
        hist = (
            (1, ((0, 1), (1, 2), (2, 3), (3, 7), (4, 7)), 4),
            (4, ((0, 4), (1, 5), (2, 6), (3, 8), (4, 9)), 7),
        )
        for mode in ("cert_two", "target_cert", "near_budget"):
            self.assertEqual(choose_certified((7, 8, 8), 7, hist, 7, mode), 7)

    def test_obsolete_card_preferred_to_other_future_safe_filler(self):
        hist = ((4, ((0, 9), (1, 9), (2, 6), (3, 7)), 4),)
        hand = (9, 3, 8, 8)
        self.assertEqual(choose_certified(
            hand, 4, hist, 9, "cert_two"), 3)

    def test_reject_unregistered_modes_and_player_counts(self):
        with self.assertRaises(ValueError):
            H373Opening(3, "cert_two")
        with self.assertRaises(ValueError):
            H373Opening(6, "fake")
        with self.assertRaises(ValueError):
            choose_certified((2, 3), 2, (), 3, "old")
        self.assertEqual(len(MODES), 6)

    def test_exact_original_game_replay_and_cut(self):
        for n in (4, 5, 6):
            hands = deal(n, Random(373000 + n))
            assert Counter(v for hand in hands for v in hand) == Counter(
                {r: 3 for r in range(1, 11)})
            for mode in MODES:
                policy = H373Opening(n, mode)
                target, prefix, remainder = opening_only(hands, n, policy)
                won, full = play(hands, policy,
                                 Random(373000 + n), trace=True)
                self.assertEqual(full[:len(prefix)], prefix)
                self.assertEqual((independent_replay(hands, full) > 10), won)
                self.assertLessEqual(len(full), ROUNDS[n])
                if not won:
                    self.assertEqual(len(full), ROUNDS[n])
                if target <= 10:
                    self.assertEqual(len(prefix), CUT[n])
                if n == 4 and target <= 10:
                    self.assertEqual(tuple(map(len, remainder)), (2, 2, 1, 1))


if __name__ == "__main__":
    unittest.main()
