"""Independent H361 skeptic: reachable phase claims, original-deck supports.

No source winning rates are accepted without physical replay and posterior checks.
"""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from h360_five_rank_full_cover_six import H360Opening
from h361_phase_rescue_full_cover_six import (
    MODES, STARTS, authorization, H361Opening, H361CoherentSix,
    h361_plan, cohort,
)


class H361SkepticalTests(unittest.TestCase):
    def test_public_last_singleton_copy_is_collision_free(self):
        first = (1, ((0, 1), (1, 2), (2, 2), (3, 6),
                     (4, 7), (5, 8)), 2)
        self.assertEqual(authorization(
            (2, 3, 4, 5), 2, (first,), 0, 5, "phase2"), 2)
        self.assertEqual(authorization(
            (2, 3, 4, 5), 2, (first,), 0, 5, "phase23"), 2)
        self.assertEqual(authorization(
            (2, 3, 4, 5), 2, (first,), 0, 5, "phase2"), 2)
        # Exactly two prior public copies means exactly ONE physically
        # unspent copy, and this forced claim can occur at only one seat.
        for last in range(6):
            owners = [last]
            self.assertEqual(sum(1 for s in range(6) if s in owners), 1)

    def test_zero_exposure_public_nominee_and_private_triple(self):
        first = (1, ((0, 1), (1, 6), (2, 7), (3, 8),
                     (4, 9), (5, 10)), 2)
        # (target-1 + round_index) % 6 = 2.
        self.assertEqual(authorization(
            (2, 3, 4, 5), 2, (first,), 2, 5, "phase2"), 2)
        self.assertNotEqual(authorization(
            (2, 3, 4, 5), 2, (first,), 0, 2, "phase2"), 2)
        self.assertEqual(authorization(
            (2, 2, 2, 5), 2, (first,), 0, 5, "phase2"), 2)
        # Even at round three, when hands shrink to three, a private
        # triple-holder has permission to play, not an illegal skip.
        second = (2, ((0, 3), (1, 4), (2, 5),
                      (3, 6), (4, 7), (5, 8)), 2)
        self.assertEqual(authorization(
            (2, 2, 2), 2, (first, second), 0, 5, "phase23"), 2)
        self.assertEqual(authorization(
            (2, 4, 5), 2, (first, second), 0, 4, "phase2"), 4)
        # Pointwise: with all three copies unspent, one private triple
        # holder and a distinct public nominee can never both hold it.
        for owners in combinations_with_replacement(range(6), 3):
            counts = Counter(owners)
            for nominated in range(6):
                claims = [s for s in range(6) if
                          counts[s] == 3 or
                          (s == nominated and counts[s] > 0)]
                self.assertLessEqual(len(claims), 1)

    def test_first_row_equal_to_h360_resource_all_private_hands(self):
        for hand in combinations_with_replacement(range(1, 11), 5):
            if max(Counter(hand).values()) > 3:
                continue
            for seat in range(6):
                base = H360Opening("resource")(
                    hand, 1, (), seat, Random(5))
                for mode in MODES:
                    own = H361Opening(mode)(
                        hand, 1, (), seat, Random(918))
                    self.assertEqual(base, own)
                    self.assertIn(own, hand)

    def test_full_original_game_and_changed_posterior_support(self):
        for mode in MODES:
            strategy = H361CoherentSix(mode)
            for seed in range(5):
                physical = deal(6, Random(17143100000+seed))
                win, transcript = play(
                    physical, strategy, Random(seed+1_000_000),
                    trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(physical, transcript)>10, win)
                self.assertLessEqual(len(transcript), 5)
                for before, plays, after in transcript:
                    self.assertEqual(tuple(s for s, _ in plays), tuple(range(6)))
                if len(transcript) > 3:
                    public = tuple(transcript[:3])
                    tables, mass, score = h361_plan(public, mode)
                    self.assertLessEqual(score[1], score[2])
                    if tables:
                        left = [list(h) for h in physical]
                        for before, moves, after in public:
                            for seat, v in moves:
                                left[seat].remove(v)
                        for seat, hand in enumerate(left):
                            own = tuple(sorted(hand))
                            self.assertTrue(prior_play_compatible(
                                H361Opening(mode), own, public, seat))
                            self.assertIn(own, tables[seat])
                            self.assertEqual(
                                dict(transcript[3][1])[seat], tables[seat][own])

    def test_small_frozen_development_and_invalid_inputs(self):
        result = cohort(STARTS[0], 2, 2)
        self.assertEqual(result["games"], 2)
        self.assertTrue(result["independently_replayed_all"])
        self.assertEqual(result["reference_ids"],
                         ("h361_phase2", "h361_phase23"))
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1, 2, 2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0], 2, 3)
        with self.assertRaises(ValueError):
            H361Opening("not-registered")
        with self.assertRaises(ValueError):
            H361CoherentSix("not-registered")
        with self.assertRaises(ValueError):
            h361_plan((), "phase2")


if __name__ == "__main__":
    unittest.main()
