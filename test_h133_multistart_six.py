"""Skeptical H133 tests: baseline parity, original engine, public-only choices."""
import unittest
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h133_multistart_six import H133MultiStartSix
from standard_champions import champion_standard


class H133MultiStartTests(unittest.TestCase):
    def test_rejected_unregistered_conventions(self):
        with self.assertRaises(ValueError):
            H133MultiStartSix(999)
        with self.assertRaises(ValueError):
            H133MultiStartSix(2000, 4)
        with self.assertRaises(ValueError):
            exact_public_team_plan_six((), 10000, 2, "forward",
                                       "h116", "initial", "unregistered")

    def test_baseline_exactly_backward_compatible_and_portfolio_noninferior(self):
        planned = 0
        changed = 0
        for seed in range(849600000, 849600010):
            hands = deal(6, Random(seed))
            won, history = play(hands, champion_standard(6),
                                trace=True, cards_per_turn=1)
            self.assertEqual((independent_replay(hands, history) > 10), won)
            if len(history) <= 3:
                continue
            prefix = history[:3]
            original = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h116", "initial")
            explicit = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h116", "initial", "baseline")
            self.assertEqual(original, explicit)
            proposed, mass, scores = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h116", "initial", "portfolio")
            self.assertEqual(mass, original[1])
            self.assertEqual(scores[:2], original[2][:2])
            self.assertGreaterEqual(scores[2], original[2][2])
            if proposed:
                planned += 1
                left = [list(h) for h in hands]
                for _before, moves, _after in prefix:
                    for p, v in moves:
                        left[p].remove(v)
                for seat, hand in enumerate(left):
                    pair = tuple(sorted(hand))
                    self.assertIn(pair, proposed[seat])
                    self.assertIn(proposed[seat][pair], pair)
                if proposed != original[0]:
                    changed += 1
        self.assertGreater(planned, 0)
        print("H133_SKEPTICAL", "planned", planned, "changed", changed)

    def test_private_decisions_and_simultaneous_original_source(self):
        champion = champion_standard(6)
        proposal = H133MultiStartSix()
        for seed in range(849700000, 849700012):
            hands = deal(6, Random(seed))
            original_won, old = play(hands, champion, trace=True,
                                    cards_per_turn=1)
            proposed_won, new = play(hands, proposal, trace=True,
                                    cards_per_turn=1)
            self.assertEqual(old[:3], new[:3])
            self.assertEqual(independent_replay(hands, new) > 10, proposed_won)
            self.assertEqual(independent_replay(hands, old) > 10, original_won)
            for rnd, (_before, moves, _after) in enumerate(new):
                self.assertEqual(tuple(p for p, _v in moves), tuple(range(6)))
            if len(old) <= 3:
                continue
            left = [list(h) for h in hands]
            for _before, moves, _after in old[:3]:
                for p, v in moves:
                    left[p].remove(v)
            public = old[:3]
            for player in range(6):
                hand = tuple(left[player])
                a = proposal(hand, public[-1][2], public, player, Random(1))
                b = proposal(tuple(reversed(hand)), public[-1][2],
                             public, player, Random(283))
                self.assertEqual(a, b)
                self.assertIn(a, hand)


if __name__ == "__main__":
    unittest.main()
