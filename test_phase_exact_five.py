"""Independent exact-posterior gate for a five-seat changing opening.

Unlike FifthFive, FiveExact accepts the ACTUAL deterministic opening as its
base, and prior_play_compatible replays that policy on hypothetical hands.
This verifies a valid path to future opening/endgame joint experiments.
No transfer of hard-coded FifthFive or FourthFive tables is attempted.
"""
import unittest
from random import Random
from game import deal, play
from phase_horizon_standard import HorizonSchedule
from five_exact import FiveExact, five_scores
from test_five_exact import independent_brute
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay


class ChangingOpeningExactFiveTests(unittest.TestCase):
    def test_posterior_conditioned_on_actual_phase_opening(self):
        base = HorizonSchedule(5, 1, 5, 3)
        verified = 0
        for seed in range(104300000, 104300100):
            hands = deal(5, Random(seed))
            _, hist = play(hands, base, trace=True, cards_per_turn=1)
            if len(hist) < 5:
                continue
            prefix = hist[:4]
            remaining = [list(h) for h in hands]
            for _, choices, _ in prefix:
                for p, v in choices:
                    remaining[p].remove(v)
            for p in range(5):
                self.assertTrue(prior_play_compatible(base,
                                tuple(remaining[p]), prefix, p),
                                (seed, p, remaining[p]))
            target = prefix[-1][2]
            seat = (target - 1) % 5
            pair = tuple(remaining[seat])
            if pair[0] == pair[1]:
                continue
            exact = five_scores(base, pair, target, prefix, seat)
            if exact[2] > 600:
                continue
            brute = independent_brute(base, pair, target, prefix, seat)
            self.assertEqual(exact, brute, (seed, seat, pair))
            baseline = base(pair, target, prefix, seat, Random(0))
            choice = FiveExact(base)(pair, target, prefix, seat, Random(0))
            scores = {pair[0]: exact[0], pair[1]: exact[1]}
            self.assertGreaterEqual(scores[choice], scores[baseline])
            verified += 1
            if verified >= 2:
                break
        self.assertGreaterEqual(verified, 1)

    def test_full_game_replay_with_opening_aware_single_responder(self):
        base = HorizonSchedule(5, 1, 5, 3)
        improved = FiveExact(base)
        for seed in (104300125, 104300126, 104300127):
            hands = deal(5, Random(seed))
            win, hist = play(hands, improved, trace=True, cards_per_turn=1)
            self.assertEqual(independent_replay(hands, hist) > 10, win)
            self.assertEqual(len(hist[0][1]), 5)


if __name__ == "__main__":
    unittest.main()
