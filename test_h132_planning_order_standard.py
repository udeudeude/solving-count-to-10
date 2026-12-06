"""Independent H132 original-engine checks of extra sweeps and seat order."""
import unittest
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h132_planning_order_standard import (
    ReorderedTeamSix, alternative, conditional_comparison,
)
from standard_champions import pre_h154_four, pre_h141_five, pre_h160_standard


class H132ExtraSweepsTests(unittest.TestCase):
    def test_known_original_standard_engine_and_private_only(self):
        cuts = {4: 6, 5: 4, 6: 3}
        for players in (4, 5, 6):
            old = (pre_h154_four() if players == 4 else
                   pre_h141_five() if players == 5 else pre_h160_standard(6))
            new = alternative(players)
            for seed in range(8):
                hands = deal(players, Random(844000000 + players * 1000 + seed))
                a, oldtrace = play(hands, old, trace=True, cards_per_turn=1)
                b, newtrace = play(hands, new, trace=True, cards_per_turn=1)
                self.assertEqual(oldtrace[:cuts[players]], newtrace[:cuts[players]])
                self.assertEqual(independent_replay(hands, oldtrace) > 10, a)
                self.assertEqual(independent_replay(hands, newtrace) > 10, b)
                for rnd, (_before, moves, _after) in enumerate(newtrace):
                    self.assertEqual(
                        tuple(p for p, _v in moves),
                        tuple(p for p, hand in enumerate(hands) if len(hand) > rnd))
                if len(oldtrace) > cuts[players]:
                    a_mass, b_mass, total, _ = conditional_comparison(
                        players, oldtrace[:cuts[players]])
                    self.assertGreaterEqual(b_mass, a_mass)
                    self.assertGreaterEqual(total, b_mass)
                    left = [list(h) for h in hands]
                    for _before, moves, _after in oldtrace[:cuts[players]]:
                        for p, v in moves:
                            left[p].remove(v)
                    for p, hand in enumerate(left):
                        if not hand:
                            continue
                        hist = oldtrace[:cuts[players]]
                        select = new(tuple(hand), hist[-1][2], hist, p, Random(1))
                        self.assertIn(select, hand)
                        self.assertEqual(select, new(
                            tuple(reversed(hand)), hist[-1][2], hist, p, Random(17)))

    def test_best_order_is_a_true_conditional_maximum(self):
        eligible = 0
        for seed in range(844600000, 844600030):
            original = deal(6, Random(seed))
            _result, trace = play(original, pre_h160_standard(6),
                                  trace=True, cards_per_turn=1)
            if len(trace) <= 3:
                continue
            prefix = trace[:3]
            f, mf, af = exact_public_team_plan_six(
                prefix, 10000, 3, "forward", "h116", "initial")
            r, mr, ar = exact_public_team_plan_six(
                prefix, 10000, 3, "reverse", "h116", "initial")
            best, mb, ab = exact_public_team_plan_six(
                prefix, 10000, 3, "best", "h116", "initial")
            self.assertEqual(mf, mr)
            self.assertEqual(mf, mb)
            self.assertEqual(ab[2], max(af[2], ar[2]))
            self.assertEqual(best, r if ar[2] > af[2] else f)
            eligible += int(bool(mb))
        self.assertGreater(eligible, 0)

    def test_invalid_protocols(self):
        with self.assertRaises(ValueError):
            ReorderedTeamSix(1)
        with self.assertRaises(ValueError):
            ReorderedTeamSix(3, "random")
        with self.assertRaises(ValueError):
            alternative(3)
        with self.assertRaises(ValueError):
            conditional_comparison(4, ())


if __name__ == "__main__":
    unittest.main()
