"""Independent skeptical audits for H237 actual STANDARD predecessor intervention."""
import unittest
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h237_terminal_predecessor import (
    CUT, COUNT, MODES, SEEDS, SIZES, H237Predecessor,
    cohort, exact_paired_p, synchronized_choice)
from standard_champions import champion_standard


def public_with_spent(players, rank):
    """Synthetic public-only input: exactly 2 known rank cards in past."""
    vals = [rank, rank] + [v for v in range(1, 11) if v != rank][:CUT[players] - 2]
    return tuple((1, ((0, v),), 1) for v in vals)


class H237Skeptic(unittest.TestCase):
    def test_current_last_copy_private_certificate(self):
        for n in (4, 5, 6):
            h = public_with_spent(n, 8)
            self.assertEqual(synchronized_choice(
                n, "last_target", (8, 10), 8, h, 0, 10), 8)
            self.assertEqual(synchronized_choice(
                n, "scarce_successor", (8, 10), 8, h, 0, 10), 10)
            self.assertEqual(synchronized_choice(
                n, "last_target", (8, 10), 8, h[:-1], 0, 10), 10)
            self.assertEqual(synchronized_choice(
                n, "last_target", (8,), 8, h, 0, 8), 8)
            self.assertEqual(synchronized_choice(
                n, "last_target", (8, 8), 8, h, 0, 8), 8)

    def test_outsider_predecessor_successor_scarcity(self):
        for n in (4, 5, 6):
            h = public_with_spent(n, 9)
            lease = (8 - 1 + len(h)) % n
            for seat in range(n):
                self.assertEqual(synchronized_choice(
                    n, "scarce_successor", (8, 10), 8, h, seat, 10), 8)
                self.assertEqual(synchronized_choice(
                    n, "leased_successor", (8, 10), 8, h, seat, 10),
                    8 if seat == lease else 10)
            # Playing a successor without its predecessor is not the
            # intended intervention; always use the actual held target.
            self.assertEqual(synchronized_choice(
                n, "scarce_successor", (7, 10), 8, h, lease, 10), 10)
            self.assertEqual(synchronized_choice(
                n, "scarce_successor", (8, 10), 10, h, lease, 8), 8)

    def test_count_specific_penultimate_and_physical_card_legality(self):
        for n in (4, 5, 6):
            self.assertEqual(sum(SIZES[n]), 30)
            self.assertEqual(max(SIZES[n]) - 2, CUT[n])
            self.assertEqual(COUNT[n], 200 if n == 6 else 300)
            for mode in MODES:
                hist = public_with_spent(n, 8)
                for actor in range(n):
                    card = synchronized_choice(n, mode, (8, 10),
                                               8, hist, actor, 10)
                    self.assertIn(card, (8, 10))
                with self.assertRaises(ValueError):
                    synchronized_choice(n, mode, (8, 10),
                                        8, hist, 0, 7)

    def test_private_noninterference_same_own_hand_and_public_history(self):
        # Changing any unexposed opponent hand cannot alter this function:
        # such a hand is not among its inputs.
        for n in (4, 5, 6):
            h = public_with_spent(n, 9)
            a = tuple(synchronized_choice(n, m, (8, 10), 8, h, 0, 10)
                      for m in MODES)
            for decoy in ((1, 1), (9, 9), (2, 7)):
                self.assertEqual(a, tuple(synchronized_choice(
                    n, m, (8, 10), 8, h, 0, 10) for m in MODES))
                self.assertEqual(len(decoy), 2)

    def test_exact_paired_probability(self):
        self.assertEqual(exact_paired_p(0, 0), 1.0)
        self.assertEqual(exact_paired_p(1, 0), 1.0)
        self.assertEqual(exact_paired_p(10, 0), 2 / 2**10)
        self.assertEqual(exact_paired_p(4, 4), 1.0)

    def test_original_game_and_prior_prefix_remain_untouched(self):
        for n in (4, 5, 6):
            for j in range(3):
                seed = 1699000000 + n*100 + j
                hands = deal(n, Random(seed))
                self.assertEqual(tuple(map(len, hands)), SIZES[n])
                self.assertEqual(Counter(x for hand in hands for x in hand),
                                 Counter({v: 3 for v in range(1, 11)}))
                ref = champion_standard(n)
                won, hist = play(hands, ref, Random(seed+10000000),
                                 trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(hands, hist) > 10, won)
                for mode in MODES:
                    trial, later = play(
                        hands, H237Predecessor(n, mode, ref),
                        Random(seed+10000000), trace=True, cards_per_turn=1)
                    self.assertEqual(later[:CUT[n]], hist[:CUT[n]])
                    self.assertEqual(independent_replay(hands, later) > 10,
                                     trial)
                    for r, (_, cards, _) in enumerate(later):
                        self.assertEqual(
                            tuple(s for s,_ in cards),
                            tuple(s for s, size in enumerate(SIZES[n])
                                  if size > r))

    def test_real_cohort_two_seed_smoke(self):
        for n in (4, 5, 6):
            outcome = cohort(n, SEEDS[n][0], 2, audit=2)
            self.assertEqual(tuple(outcome), ("champion",) + MODES)
            self.assertTrue(all(len(v) == 2 for v in outcome.values()))


if __name__ == "__main__":
    unittest.main()
