"""Independent safety and posterior consistency checks for JointFive."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from five_exact import five_champion
from final_round_reservation import independent_replay
from joint_five import JointFive, designated_seats, public_worlds, public_team_plan


def state(seed):
    hands = deal(5, Random(seed))
    _, hist = play(hands, five_champion(), Random(seed + 10000000), trace=True)
    if len(hist) <= 4:
        return None
    remain = [list(h) for h in hands]
    for _, moves, _ in hist[:4]:
        for player, value in moves:
            remain[player].remove(value)
    return hist[:4], tuple(tuple(sorted(h)) for h in remain)


class JointFiveTests(unittest.TestCase):
    def test_both_seats_publicly_designated(self):
        self.assertEqual(designated_seats(1, "target"), (0, 1))
        self.assertEqual(designated_seats(5, "target"), (4, 0))
        self.assertEqual(designated_seats(8, "fixed"), (0, 1))

    def test_compatible_real_deals_and_posterior_monotonicity(self):
        checked = 0
        for seed in range(94500000, 94500012):
            sample = state(seed)
            if sample is None:
                continue
            history, real = sample
            if any(sum(v == number for _, moves, _ in history for _, v in moves) == 3
                   for number in range(history[-1][2], 11)):
                continue
            seats, worlds, norm = public_worlds(history)
            self.assertGreater(norm, 0)
            self.assertLessEqual(norm, 113400)
            ownpair = (real[seats[0]], real[seats[1]])
            self.assertTrue(any((a,b) == ownpair for a,b,_,_ in worlds),
                            (seed, ownpair))
            _, mapping, diag = public_team_plan(history)
            self.assertGreaterEqual(diag[1], diag[0])
            self.assertEqual(diag[2], norm)
            for p in seats:
                self.assertIn(real[p], mapping[p])
                self.assertIn(mapping[p][real[p]], real[p])
            checked += 1
        self.assertGreater(checked, 2)

    def test_public_policy_and_independent_game_replay(self):
        base = five_champion()
        for mode in ("fixed","target"):
            strategy = JointFive(base, mode)
            for seed in range(94600000, 94600010):
                hands = deal(5, Random(seed))
                win, hist = play(hands, strategy, Random(seed+10000000), trace=True)
                self.assertEqual(independent_replay(hands,hist)>10,win)
                self.assertEqual(len(hands), 5)

    def test_no_early_round_deviation(self):
        base = five_champion()
        strategy = JointFive(base, "target")
        for seed in range(94700000, 94700012):
            hands = deal(5, Random(seed))
            base_win, base_hist = play(hands, base, trace=True)
            joint_win, joint_hist = play(hands, strategy, trace=True)
            self.assertEqual(base_hist[:4], joint_hist[:4])
            for r, (_,moves,_) in enumerate(joint_hist):
                self.assertEqual(len(moves), 5)


if __name__ == "__main__":
    unittest.main()
