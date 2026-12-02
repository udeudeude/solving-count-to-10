"""Independent tests for final-round reservation and six-player oracle."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from final_round_reservation import (
    ReserveFinalOwner, champion, advance, omniscient_two_round_possible,
    independent_replay,
)


class FinalRoundTests(unittest.TestCase):
    def test_exact_final_owner_reservation(self):
        # Player zero owns 3 and 9 on the final (fifth) round of six-player mode.
        base = lambda hand, target, history, player, rng: hand[0]
        policy = ReserveFinalOwner(6, base)
        fake_history = ((1, (), 1), (1, (), 1), (1, (), 1))
        self.assertEqual(policy((3, 5), 5, fake_history, 0, Random(1)), 5)
        self.assertEqual(policy((5, 3), 5, fake_history, 0, Random(1)), 5)
        self.assertEqual(policy((3, 9), 5, fake_history, 0, Random(1)), 3)
        self.assertEqual(policy((3, 3), 5, fake_history, 0, Random(1)), 3)
        self.assertEqual(policy((3, 5), 5, fake_history[:2], 0, Random(1)), 3)

    def test_guard_and_reverse_are_distinct(self):
        base = lambda hand, target, history, player, rng: hand[0]
        history = ((1, (), 1), (1, (), 1), (1, (), 1))
        # If targeting 5, a guarded strategy keeps baseline's chosen 5.
        self.assertEqual(ReserveFinalOwner(6, base, 8)((5, 9), 5, history, 0, Random(0)), 5)
        # Player zero final-owns 9, so standard reservation plays 5 now.
        self.assertEqual(ReserveFinalOwner(6, base)((5, 9), 5, history, 0, Random(0)), 5)
        self.assertEqual(ReserveFinalOwner(6, base, reverse=True)((5, 9), 5, history, 0, Random(0)), 9)

    def test_omnipotent_oracle_only_in_diagnostic(self):
        state = [(9, 1), (10, 2), (1, 2), (3, 4), (5, 6), (7, 8)]
        self.assertTrue(omniscient_two_round_possible(state, 9))
        blocked = [(9, 9)] * 6
        self.assertFalse(omniscient_two_round_possible(blocked, 9))

    def test_no_private_hand_sharing_and_independent_replay(self):
        for n in (4, 5, 6):
            standard = champion(n)
            for policy in (standard, ReserveFinalOwner(n, standard)):
                for seed in range(45):
                    hands = deal(n, Random(71000000 + seed))
                    original = [list(hand) for hand in hands]
                    win, trace = play(hands, policy, trace=True)
                    self.assertEqual(hands, original)
                    self.assertEqual(independent_replay(hands, trace) > 10, win)

    def test_six_player_forced_last_round_characterization(self):
        # At the start of round five, each of six players has one card.
        # Every as-yet-needed value MUST have exactly one surviving copy,
        # which is also sufficient since all remaining cards are forced.
        standard = champion(6)
        for seed in range(65):
            hands = deal(6, Random(72000000 + seed))
            won, history = play(hands, standard, trace=True)
            if len(history) < 5:
                self.assertTrue(won)
                continue
            before, final_moves, after = history[4]
            public = Counter(v for _, moves, _ in history[:4] for _, v in moves)
            predicted = all(3 - public[v] == 1 for v in range(before, 11))
            self.assertEqual(predicted, after == 11)
            self.assertEqual(won, after == 11)

    def test_omniscient_endgame_oracle_upper_bounds_actual_team(self):
        baseline = champion(6)
        for seed in range(90):
            initial = deal(6, Random(73000000 + seed))
            won, history = play(initial, baseline, trace=True)
            if len(history) <= 3:
                self.assertTrue(won)
                continue
            hands = [list(h) for h in initial]
            target = 1
            for before, choices, after in history[:3]:
                self.assertEqual(before, target)
                for player, value in choices:
                    hands[player].remove(value)
                target = after
            self.assertTrue(all(len(h) == 2 for h in hands))
            if won:
                self.assertTrue(omniscient_two_round_possible(hands, target))


if __name__ == "__main__":
    unittest.main()
