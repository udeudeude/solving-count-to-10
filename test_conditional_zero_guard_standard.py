"""H112 skeptical checks: no hidden hands in live policy; conditioned support."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import PolicyConditionedPosterior
from standard_champions import champion_standard, pre_h116_six, pre_h127_five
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


class CounterexampleWitnessTests(unittest.TestCase):
    def test_distinct_physical_five_and_six_certificate_activation(self):
        """Frozen exploratory seeds: certificates have DIFFERENT support.

        Five: anonymous guard switches although the conditioned guard does not.
        Six: conditioned guard switches although anonymous guard does not.
        This demonstrates strict policy-conditioning effects with actual,
        original-engine physical deals but does NOT establish extra wins.
        """
        from anonymous_terminal_standard import AnonymousTerminal, anonymous_scores
        for players, seed in ((5, 933500050), (6, 934600050)):
            physical = deal(players, Random(seed))
            # Frozen H112 comparison policies. Updating champion_standard must not
            # retroactively rewrite historical physical counterexamples.
            reference = pre_h127_five() if players == 5 else pre_h116_six()
            arms = {
                "old": reference,
                "anonymous": AnonymousTerminal(players, reference, "all", 0, True),
                "conditional": ConditionalZeroGuard(players, reference),
                "union": ConditionalZeroGuard(players, reference, "union"),
            }
            transcripts = {}
            outcomes = {}
            for name, policy in arms.items():
                won, transcript = play(physical, policy,
                                       Random(seed + 10_000_000),
                                       trace=True, cards_per_turn=1)
                transcripts[name], outcomes[name] = transcript, won
                self.assertEqual(independent_replay(physical, transcript) > 10, won)
                self.assertEqual(transcript[:CUT[players]],
                                 transcripts["old"][:CUT[players]])
            if players == 5:
                changed = "anonymous"
                self.assertEqual(transcripts["conditional"], transcripts["old"])
            else:
                changed = "conditional"
                self.assertEqual(transcripts["anonymous"], transcripts["old"])
            self.assertNotEqual(transcripts[changed], transcripts["old"])
            self.assertEqual(transcripts["union"], transcripts[changed])
            self.assertFalse(outcomes["old"])
            self.assertFalse(outcomes[changed])
            left = [list(hand) for hand in physical]
            prefix = transcripts["old"][:CUT[players]]
            for _before, moves, _after in prefix:
                for p, value in moves:
                    left[p].remove(value)
            old_moves = dict(transcripts["old"][CUT[players]][1])
            new_moves = dict(transcripts[changed][CUT[players]][1])
            diverged = [p for p, v in old_moves.items() if v != new_moves[p]]
            self.assertEqual(len(diverged), 1)
            p = diverged[0]
            old_rank = old_moves[p]
            new_rank = new_moves[p]
            post = PolicyConditionedPosterior(
                players, reference, tuple(left[p]), prefix, p)
            self.assertTrue(post.supports(left))
            a, b, _norm = post.scores()
            values = {left[p][0]: a, left[p][1]: b}
            anonymous, _ = anonymous_scores(
                players, tuple(sorted(left[p])), prefix[-1][2], prefix)
            anonymous = dict(anonymous)
            if players == 5:
                self.assertEqual(anonymous[old_rank], 0)
                self.assertGreater(anonymous[new_rank], 0)
                self.assertEqual(values[old_rank], 0)
                self.assertEqual(values[new_rank], 0)
            else:
                self.assertEqual(values[old_rank], 0)
                self.assertGreater(values[new_rank], 0)
                self.assertGreater(anonymous[old_rank], 0)

if __name__ == "__main__":
    unittest.main()
