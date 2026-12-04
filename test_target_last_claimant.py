"""Independently challenge nonowner-target-last and preserve original rules."""
import unittest
from random import Random

from claimant_relay_standard import ClaimantRelay
from target_last_claimant import cohort, policies
from game import deal, play
from final_round_reservation import independent_replay


class TargetLastTests(unittest.TestCase):
    def test_unassigned_target_goes_after_other_future(self):
        for n in (5, 6):
            # Seat 3 is not target owner or owner of 8 in opening round.
            seat = 3 if n == 5 else 2
            old = ClaimantRelay(n, "fixed")
            new = ClaimantRelay(n, "fixed", nonowner_target_last=True)
            self.assertEqual(old((1, 8), 1, (), seat, Random(0)), 1)
            self.assertEqual(new((1, 8), 1, (), seat, Random(0)), 8)

    def test_certified_target_still_takes_priority(self):
        for n in (5, 6):
            policy = ClaimantRelay(n, "fixed", nonowner_target_last=True)
            self.assertEqual(policy((1, 1, 1, 8), 1, (), 3, Random(0)), 1)
            self.assertIn(policy((1,), 1, (), 3, Random(0)), (1,))

    def test_public_legal_one_card_independent_physical_replay(self):
        for n in (5, 6):
            for seed in range(14050000, 14050080):
                hands = deal(n, Random(seed))
                for key, policy in policies(n).items():
                    win, history = play(hands, policy, trace=True,
                                        cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, history) > 10,
                                     win, (n, seed, key))
                    self.assertTrue(all(len(moves) == n for _, moves, _ in history))

    def test_default_relay_keeps_original_behavior(self):
        for n in (5, 6):
            for seed in range(14060000, 14060060):
                hands = deal(n, Random(seed))
                a = ClaimantRelay(n, "baton_absent")
                b = ClaimantRelay(n, "baton_absent",
                                 nonowner_target_last=False)
                self.assertEqual(play(hands, a), play(hands, b))


if __name__ == "__main__":
    unittest.main()
