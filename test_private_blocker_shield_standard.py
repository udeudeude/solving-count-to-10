"""Skeptical checks for private numerical monopoly blocker certificates."""
import unittest
from random import Random

from private_blocker_shield_standard import (
    PrivateBlockerShield, monopoly_blockers, cohort, policies)
from game import deal, play
from final_round_reservation import independent_replay


class FixedFive:
    def __call__(self, hand, target, history, player, rng):
        return 5 if 5 in hand else min(hand)


class TestPrivateBlockerShield(unittest.TestCase):
    def test_local_private_monopoly_proof(self):
        # One 2 is publicly spent; BOTH surviving 2s are private to the
        # player. The publicly last 5 cannot count if they reveal it.
        history = ((1, ((0, 2), (1, 5), (2, 5)), 1),)
        hand = (2, 2, 5, 8)
        self.assertEqual(monopoly_blockers(hand, 2, 5, history), (2,))
        policy = PrivateBlockerShield(FixedFive())
        self.assertEqual(policy(hand, 2, history, 0, Random(0)), 2)
        # One owned copy of 2 does NOT certify that another seat lacks 2.
        self.assertEqual(monopoly_blockers((2, 5, 8), 2, 5, history), ())
        self.assertEqual(policy((2, 5, 8), 2, history, 0, Random(0)), 5)

    def test_not_a_false_remote_copy_claim(self):
        history = ((1, ((0, 3), (1, 3), (2, 5)), 1),)
        # The 5 is NOT yet the third physically played copy.
        self.assertEqual(monopoly_blockers((3, 5), 3, 5, history), ())

    def test_independent_physical_game_replay(self):
        for n, size in ((5, 32), (6, 10)):
            arms = policies(n)
            for k in range(size):
                seed = 409000000 + n*10000 + k
                hands = deal(n, Random(seed))
                outcome = {}
                for name, strategy in arms.items():
                    win, transcript = play(
                        hands, strategy, Random(seed+10_000_000),
                        trace=True, cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, transcript)>10,
                                     win)
                    self.assertTrue(all(len(moves)==n
                                        for _,moves,_ in transcript))
                    outcome[name] = win
                self.assertFalse(outcome["champion"] and not outcome["early"])
                self.assertFalse(outcome["early"] and
                                 not outcome["private_blocker"])


if __name__ == "__main__":
    unittest.main()
