"""Skeptical separately scored legal originals for H516, no hand leakage."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h516_two_rank_claimant_opening import (
    BLOCKS, MODES, charts, choose_original, score_physical, paired_p, trial
)


class H516Tests(unittest.TestCase):
    def test_chart_roles_distinct_and_predeal(self):
        self.assertEqual(charts(4), ((0,), (1, 2)))
        self.assertEqual(charts(5), ((0, 1), (2, 3)))
        self.assertEqual(charts(6), ((0, 1), (2, 3)))
        with self.assertRaises(ValueError):
            charts(3)
        for n in (4, 5, 6):
            first, second = charts(n)
            self.assertFalse(set(first) & set(second))
            self.assertTrue(set(first + second).issubset(range(n)))

    def test_exact_one_card_private_ownership_each_original_mode(self):
        for n in (4, 5, 6):
            for seed in range(20409990000 + n * 100, 20409990004 + n * 100):
                hands = deal(n, Random(seed))
                for mode in MODES:
                    moves = choose_original(hands, n, seed, mode)
                    self.assertEqual(tuple(seat for seat, _ in moves),
                                     tuple(range(n)))
                    self.assertTrue(all(value in hands[seat]
                                        for seat, value in moves))
                    s = score_physical(hands, moves)
                    c = Counter(value for _, value in moves)
                    t = 1
                    while t <= 10 and c[t] == 1:
                        t += 1
                    self.assertEqual(s["target"], t)
                    self.assertEqual(s["through_two"], int(t >= 3))
                    self.assertEqual(s["first_row_public_rank_death"],
                                     int(any(c[v] == 3
                                             for v in range(t, 11))))

    def test_independent_real_engine_simultaneous_first_row(self):
        for n in (4, 5, 6):
            hands = deal(n, Random(20409999000 + n))
            for mode in MODES:
                moves = choose_original(hands, n, 20409999000 + n, mode)
                def replay_own(hand, target, history, seat, rng):
                    if not history:
                        return dict(moves)[seat]
                    return min(hand)
                won, history = play(hands, replay_own, Random(123),
                                    cards_per_turn=1, trace=True)
                self.assertEqual(history[0][0], 1)
                self.assertEqual(history[0][1], moves)
                self.assertEqual(history[0][2],
                                 score_physical(hands, moves)["target"])
                self.assertTrue(won or len(history) == (7 if n == 4
                                                       else 30 // n))

    def test_forced_rank12_filler_does_not_invent_cards(self):
        # A FIVE seat can theoretically hold all six physical 1/2 cards.
        # No rank >=3 is available; must still act legally.
        hands = ((1, 1, 1, 2, 2, 2), (3, 4, 5, 6, 7, 8),
                 (3, 4, 5, 6, 7, 8), (3, 4, 5, 6, 7, 8),
                 (3, 4, 5, 6, 7, 8))
        for mode in ("rank12_low", "rank12_high"):
            moves = choose_original(hands, 5, 1, mode)
            self.assertEqual(moves[0], (0, 1))
            self.assertEqual(len(moves), 5)
            self.assertTrue(all(rank in hands[seat] for seat, rank in moves))

    def test_fixed_source_original_small_and_predeclared_seeds(self):
        for n in (4, 5, 6):
            z = trial(n, BLOCKS[n][0], 2)
            self.assertEqual(z["games"], 2)
            for m in MODES:
                for metric, hx in z["flags_hex"][m].items():
                    self.assertEqual(sum(bytes.fromhex(hx)),
                                     z["first_row_metrics"][m][metric])
            with self.assertRaises(ValueError):
                trial(n, BLOCKS[n][0] + 1, 2)
        with self.assertRaises(ValueError):
            trial(3, 1, 2)

    def test_exact_paired_test(self):
        self.assertEqual(paired_p(0, 0), 1.0)
        self.assertEqual(paired_p(0, 10), 1/512)
        self.assertEqual(paired_p(5, 5), 1.0)


if __name__ == "__main__":
    unittest.main()
