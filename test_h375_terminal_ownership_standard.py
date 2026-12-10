"""Skeptical deterministic public/private boundary and complete legal H375 audit."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h375_terminal_ownership_standard import (
    terminal_choice, H375Strategy, OPENINGS, TAILS, ARMS, CUT, ROUNDS,
)
from h150_fanout_prefix_ceiling import opening_only


class H375SkepticTests(unittest.TestCase):
    def test_last_public_copy_overrides_wrong_seat(self):
        history = ((1, ((0, 1), (1, 2), (2, 3), (3, 3)), 2),
                   (2, ((0, 2), (1, 4), (2, 5), (3, 6)), 3))
        self.assertEqual(terminal_choice(4, (2, 8), 2, history, 3, "owned"), 2)

    def test_private_remaining_two_copy_target_monopoly(self):
        history = ((1, ((0, 1), (1, 5), (2, 6), (3, 7)), 2),)
        self.assertEqual(terminal_choice(4, (5, 5, 8), 5, history, 0,
                                         "owned"), 5)

    def test_owned_rank_and_fallback_obsolete(self):
        history = ((1, ((0, 1), (1, 7), (2, 8), (3, 9)), 2),)
        # len(history)==1 => rank 4 owner=(4-1+1)%4=0.
        self.assertEqual(terminal_choice(4, (4, 10), 2, history, 0,
                                         "owned"), 4)
        self.assertEqual(terminal_choice(4, (1, 10), 2, history, 0,
                                         "owned"), 1)

    def test_frontier_and_min_are_distinct(self):
        self.assertEqual(terminal_choice(6, (1, 5, 9), 4, (), 3,
                                         "frontier"), 5)
        self.assertEqual(terminal_choice(6, (1, 5, 9), 4, (), 3,
                                         "min"), 1)

    def test_reject_bad_registrations(self):
        with self.assertRaises(ValueError):
            H375Strategy(3, "reference", "min")
        with self.assertRaises(ValueError):
            H375Strategy(6, "unregistered", "min")
        with self.assertRaises(ValueError):
            terminal_choice(6, (), 4, (), 2, "owned")
        self.assertEqual(len(ARMS), 9)

    def test_physical_trace_private_boundaries(self):
        for n in (4, 5, 6):
            for seed in (20374900000 + n, 20374901000 + n):
                physical = deal(n, Random(seed))
                self.assertEqual(Counter(v for hand in physical for v in hand),
                                 Counter({v: 3 for v in range(1, 11)}))
                for opening in OPENINGS:
                    for terminal in TAILS:
                        policy = H375Strategy(n, opening, terminal)
                        _t, prefix, _left = opening_only(physical, n, policy)
                        won, hist = play(physical, policy, Random(seed+10000000),
                                         trace=True, cards_per_turn=1)
                        self.assertEqual(prefix, hist[:len(prefix)])
                        self.assertEqual(independent_replay(physical, hist)>10,won)
                        self.assertLessEqual(len(hist), ROUNDS[n])
                        for _before, moves, _after in hist:
                            self.assertEqual(tuple(s for s, _v in moves),
                                             tuple(range(n)))


if __name__ == "__main__":
    unittest.main()
