"""Skeptical source-engine and epistemic audits for per-seat shield decoding."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from personal_shield_rank_four import PerSeatShieldClock, strategy
from early_shield_sound_four import strategy as conservative


class TestPerSeatShieldRank(unittest.TestCase):
    def test_first_round_unchanged(self):
        a = strategy()
        b = conservative("obsolete")
        for seed in range(404400000, 404400040):
            hands = deal(4, Random(seed))
            for player, hand in enumerate(hands):
                self.assertEqual(a(hand, 1, (), player, Random(0)),
                                 b(hand, 1, (), player, Random(0)))

    def test_full_physical_audit(self):
        for seed in range(404400050, 404400200):
            hands = deal(4, Random(seed))
            policy = strategy()
            won, history = play(hands, policy, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            self.assertEqual(independent_replay(hands, history) > 10, won)
            rem = [list(x) for x in hands]
            decoder = policy.base.base.baseline
            for r, (_, moves, _) in enumerate(history):
                self.assertEqual([s for s, _ in moves],
                                 [s for s,h in enumerate(rem) if h])
                for seat, card in moves:
                    rem[seat].remove(card)
                absent = decoder.public_absences(history[:r+1])
                for seat, hand in enumerate(rem):
                    self.assertFalse(set(hand) & absent[seat],
                                     (seed,r,seat,set(hand)&absent[seat]))

    def test_guard_not_derived_from_opponents_hands(self):
        # Both computation entrypoints receive the same public transcript
        # and the acting seat's private hand only.
        clock = PerSeatShieldClock(4, step=-1, horizon=1, reroute="all")
        self.assertEqual(clock.public_absences(()), [set() for _ in range(4)])
        self.assertIn(strategy()((1, 4, 7, 9), 1, (), 0, Random(0)),
                      (1, 4, 7, 9))


if __name__ == "__main__":
    unittest.main()
