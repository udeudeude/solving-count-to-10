"""H112 skeptical checks: no hidden hands in live policy; conditioned support."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import PolicyConditionedPosterior
from standard_champions import champion_standard
from conditional_zero_guard_standard import ConditionalZeroGuard
from anonymous_terminal_standard import CUT


class ConditionalZeroGuardTests(unittest.TestCase):
    def test_validation_and_no_extra_cards(self):
        ref = champion_standard(6)
        for args in ((4, ref), (7, ref)):
            with self.assertRaises(ValueError):
                ConditionalZeroGuard(*args)
        with self.assertRaises(ValueError):
            ConditionalZeroGuard(6, ref, "magic")
        with self.assertRaises(ValueError):
            ConditionalZeroGuard(6, ref, "union", "secret")
        a = ConditionalZeroGuard(6, ref)
        self.assertEqual(a((2, 4), 1, (), 0, Random(4)),
                         ref((2, 4), 1, (), 0, Random(4)))

    def test_source_trace_posterior_actual_world_and_no_regression(self):
        for players in (5, 6):
            original = champion_standard(players)
            new = ConditionalZeroGuard(players, original)
            combined = ConditionalZeroGuard(players, original, "union")
            for seed in (934000000 + players * 1000 + j for j in range(4)):
                hands = deal(players, Random(seed))
                outcomes = []
                histories = []
                for policy in (original, new, combined):
                    won, history = play(
                        hands, policy, Random(seed + 10_000_000),
                        trace=True, cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, history) > 10, won)
                    outcomes.append(won)
                    histories.append(history)
                self.assertFalse(outcomes[0] and not outcomes[1])
                self.assertFalse(outcomes[0] and not outcomes[2])
                self.assertEqual(histories[0][:CUT[players]],
                                 histories[1][:CUT[players]])
                self.assertEqual(histories[0][:CUT[players]],
                                 histories[2][:CUT[players]])
                if len(histories[0]) <= CUT[players]:
                    continue
                prior = histories[0][:CUT[players]]
                left = [list(hand) for hand in hands]
                for _before, moves, _after in prior:
                    for p, value in moves:
                        left[p].remove(value)
                for p in (0, players-1):
                    posterior = PolicyConditionedPosterior(
                        players, original, tuple(left[p]), prior, p)
                    self.assertTrue(posterior.supports(left), (players, seed, p))
                    score_a, score_b, mass = posterior.scores()
                    self.assertTrue(0 <= score_a <= mass)
                    self.assertTrue(0 <= score_b <= mass)


if __name__ == "__main__":
    unittest.main()
