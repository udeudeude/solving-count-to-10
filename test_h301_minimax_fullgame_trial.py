"""H301 independent own-hand/public-history, original one-card skeptics."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h300_minimax_opening import SIZES, K, choose_first_move
from h301_minimax_fullgame_trial import (
    GAMES, STARTS, H301NoPosteriorContinuation, lottery_roles, exact_paired_p,
)


class H301Skeptic(unittest.TestCase):
    def test_frozen_independent_predeal_roles(self):
        self.assertEqual(GAMES, 500)
        for n in (4, 5, 6):
            self.assertEqual(len(STARTS[n]), 2)
            for seed in [STARTS[n][0], STARTS[n][1],
                         STARTS[n][0] + 499, STARTS[n][1] + 499]:
                roles = lottery_roles(n, seed)
                self.assertEqual(len(roles), K[n])
                self.assertEqual(len(set(roles)), len(roles))
                self.assertEqual(roles, lottery_roles(n, seed))

    def test_private_monopoly_and_public_last_copy(self):
        for n in (4, 5, 6):
            rule = H301NoPosteriorContinuation(n, (0,))
            # All three remaining ones privately held; always play one.
            hand = (1, 1, 1, 7, 8)
            history = ((1, tuple((s, s + 2) for s in range(n)), 1),)
            self.assertEqual(rule(hand, 1, history, n - 1, Random(0)), 1)
            # Two public rank-one plays; last copy is certified uniquely.
            moves = tuple((s, 1 if s < 2 else s + 2) for s in range(n))
            history = ((1, moves, 1),)
            self.assertEqual(rule((1, 6, 9), 1, history, n - 1, Random(0)), 1)
            # No actual opponent hand is an input to the rule.
            self.assertEqual(rule((3, 7, 9), 1, history, n - 1, Random(0))
                             in (3, 7, 9), True)

    def test_original_complete_game_replay_and_public_attribution(self):
        for n in (4, 5, 6):
            for i in range(30):
                seed = 2301300000 + n * 1000 + i
                hands = deal(n, Random(seed))
                self.assertEqual(tuple(map(len, hands)), SIZES[n])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v: 3 for v in range(1, 11)}))
                for roles in ((0,), lottery_roles(n, seed)):
                    rule = H301NoPosteriorContinuation(n, roles)
                    won, trace = play(hands, rule, Random(seed + 10000000),
                                      trace=True, cards_per_turn=1)
                    self.assertEqual((independent_replay(hands, trace) > 10), won)
                    self.assertEqual(dict(trace[0][1]),
                        {s: choose_first_move(h, s, roles)
                         for s, h in enumerate(hands)})
                    for round_number, (_, moves, _) in enumerate(trace):
                        self.assertEqual(tuple(s for s, _ in moves),
                            tuple(s for s, h in enumerate(hands)
                                  if len(h) > round_number))

    def test_exact_paired_tail_test(self):
        self.assertEqual(exact_paired_p(0, 0), 1)
        self.assertEqual(exact_paired_p(3, 0), 0.25)
        self.assertEqual(exact_paired_p(5, 5), 1)
        self.assertLess(exact_paired_p(11, 0), 0.01)


if __name__ == "__main__":
    unittest.main()
