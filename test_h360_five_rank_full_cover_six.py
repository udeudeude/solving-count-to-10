"""Independent H360 skeptical checks: exact five-rank cover and original prior."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from h360_five_rank_full_cover_six import (
    CHART, MODES, STARTS, allowed_values, first_card,
    H360Opening, H360CoherentSix, h360_plan, cohort,
)


class H360FullCoverSkepticTests(unittest.TestCase):
    def test_every_physically_possible_private_six_five_card_hand(self):
        checked = 0
        for hand in combinations_with_replacement(range(1, 11), 5):
            if max(Counter(hand).values()) > 3:
                continue
            checked += 1
            for seat in range(6):
                safe = allowed_values(hand, seat)
                self.assertTrue(safe)
                for v in safe:
                    self.assertIn(v, hand)
                    self.assertTrue(v > 5 or hand.count(v) >= 2
                                    or seat in CHART[v-1])
                for mode in MODES:
                    chosen = first_card(hand, seat, mode)
                    self.assertIn(chosen, safe)
                    self.assertEqual(
                        chosen, first_card(tuple(reversed(hand)), seat, mode))
                    self.assertEqual(
                        chosen, H360Opening(mode)(
                            hand, 1, (), seat, Random(0)))
        self.assertGreater(checked, 1500)

    def test_every_five_rank_physical_occupancy_has_no_triple_claim(self):
        # For each rank, place its three physical copies among six seats
        # (each seat holds zero to three). Only the private counts and publicly
        # nominated seats determine whether that seat would play this rank.
        for rank in range(1, 6):
            for owners in combinations_with_replacement(range(6), 3):
                counts = Counter(owners)
                claimants = [seat for seat in range(6)
                             if counts[seat] >= 2 or
                             (counts[seat] >= 1 and seat in CHART[rank - 1])]
                self.assertLessEqual(len(claimants), 2)
        self.assertTrue(all(any(seat in row for row in CHART)
                            for seat in range(6)))

    def test_original_complete_game_legality_true_conditioned_posterior(self):
        for mode in MODES:
            opening = H360Opening(mode)
            coherent = H360CoherentSix(mode)
            for i in range(8):
                original = deal(6, Random(16179500000 + i))
                win, transcript = play(
                    original, coherent, Random(i + 10_000_000), trace=True)
                self.assertEqual(independent_replay(original, transcript)>10,
                                 win)
                self.assertLessEqual(len(transcript), 5)
                if not win:
                    self.assertEqual(len(transcript), 5)
                self.assertTrue(all(tuple(s for s, _ in moves)
                                    == tuple(range(6))
                                    for _, moves, _ in transcript))
                counts = Counter(v for _, v in transcript[0][1])
                self.assertTrue(all(counts[rank] <= 2
                                    for rank in range(1, 6)))
                if len(transcript) > 3:
                    prefix = tuple(transcript[:3])
                    tables, mass, info = h360_plan(prefix, mode)
                    self.assertLessEqual(info[1], info[2])
                    if tables:
                        leftover = [list(h) for h in original]
                        for _before, moves, _after in prefix:
                            for seat, value in moves:
                                leftover[seat].remove(value)
                        for seat, hand in enumerate(leftover):
                            own = tuple(sorted(hand))
                            self.assertTrue(prior_play_compatible(
                                opening, own, prefix, seat))
                            self.assertIn(own, tables[seat])
                            self.assertEqual(
                                dict(transcript[3][1])[seat],
                                tables[seat][own])

    def test_frozen_starts_and_source_smoke(self):
        out = cohort(STARTS[0], 2, 2)
        self.assertEqual(out["games"], 2)
        self.assertTrue(out["independent_physical_replay_all"])
        with self.assertRaises(ValueError):
            cohort(STARTS[0] + 1, 2, 2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0], 2, 3)

    def test_invalid_modes(self):
        with self.assertRaises(ValueError):
            H360Opening("other")
        with self.assertRaises(ValueError):
            H360CoherentSix("other")
        with self.assertRaises(ValueError):
            first_card((1,2,3,4,5), 0, "other")
        with self.assertRaises(ValueError):
            h360_plan((), "chain")


if __name__ == "__main__":
    unittest.main()
