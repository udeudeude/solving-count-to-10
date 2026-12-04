"""Independent skeptical checks for the public claimant relay."""
import unittest
from random import Random

from claimant_relay_standard import ClaimantRelay, candidates
from evolved_codebook import BookSix
from five_exact import five_champion
from game import deal, play
from final_round_reservation import independent_replay
from public_inference import PublicInference


class ClaimantRelayTests(unittest.TestCase):
    def test_validates_inputs(self):
        for n in (4, 7):
            with self.assertRaises(ValueError):
                ClaimantRelay(n)
        with self.assertRaises(ValueError):
            ClaimantRelay(6, "private_reveal")
        with self.assertRaises(ValueError):
            ClaimantRelay(5, "skip", 3)

    def test_rounds_one_card_public_physical_replay(self):
        for n in (5, 6):
            for seed in range(13090000, 13090035):
                hands = deal(n, Random(seed))
                for name, policy in candidates(n).items():
                    won, history = play(hands, policy, trace=True,
                                        cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, history) > 10,
                                     won, (n, name, seed))
                    self.assertTrue(all(len(moves) == n for _, moves, _ in history))
                    self.assertTrue(all(len({p for p, _ in moves}) == n
                                        for _, moves, _ in history))

    def test_public_absences_are_true_at_every_replay_point(self):
        # True hands are used ONLY in this skeptical auditor, never by policy.
        for n in (5, 6):
            for mode in ("fixed", "skip", "baton_absent", "baton_stall"):
                policy = ClaimantRelay(n, mode)
                for seed in range(13100000, 13100070):
                    hands = deal(n, Random(seed))
                    _won, history = play(hands, policy, trace=True)
                    left = [list(h) for h in hands]
                    for r in range(len(history) + 1):
                        seen = history[:r]
                        absent, _last = policy.state(seen)
                        for p in range(n):
                            self.assertFalse(absent[p].intersection(left[p]),
                                             (n, mode, seed, r, p, absent[p], left[p]))
                        if r < len(history):
                            for p, v in history[r][1]:
                                left[p].remove(v)

    def test_public_nominee_ignores_actual_private_hands(self):
        for n in (5, 6):
            for seed in range(13110000, 13110035):
                hands = deal(n, Random(seed))
                policy = ClaimantRelay(n, "baton_absent")
                _won, history = play(hands, policy, trace=True)
                for r in range(len(history)):
                    public_prefix = history[:r]
                    absent, prev = policy.state(public_prefix)
                    first = policy.nominate(history[r][0], r, absent, prev,
                                            public_prefix)
                    self.assertEqual(first, policy.nominate(
                        history[r][0], r, absent, prev, public_prefix))
                    self.assertTrue(0 <= first < n)

    def test_five_one_step_relay_winwise_equivalence(self):
        baseline = five_champion()
        unchanged = (ClaimantRelay(5, "fixed"),
                     ClaimantRelay(5, "skip"),
                     ClaimantRelay(5, "baton_absent", 1),
                     ClaimantRelay(5, "baton_stall", 1))
        for seed in range(13120000, 13121000):
            hands = deal(5, Random(seed))
            old = play(hands, baseline)
            for policy in unchanged:
                self.assertEqual(play(hands, policy), old, (seed, policy))
        # For a potentially winnable public state (r<5), the original
        # five-player owner and +1 baton are identical if target stalled.
        policy = ClaimantRelay(5, "baton_absent", 1)
        for t in range(1, 11):
            for r in range(1, 5):
                self.assertEqual(
                    (policy.starting(t, r-1)+1) % 5,
                    policy.starting(t, r))

    def test_existing_four_player_standard_unequal_hands(self):
        for seed in range(13130000, 13130030):
            hands = deal(4, Random(seed))
            self.assertEqual(sorted(len(h) for h in hands), [7, 7, 8, 8])
            for policy in (PublicInference(4, "cycle", "owner_certificate", 1),):
                won, history = play(hands, policy, trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(hands, history) > 10, won)
                self.assertTrue(all(len(moves) == sum(
                    len(h) > r for h in hands)
                    for r, (_target, moves, _after) in enumerate(history)))


if __name__ == "__main__":
    unittest.main()
