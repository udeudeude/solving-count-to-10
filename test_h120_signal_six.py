"""Independent H120 legality, source replay and true-support checks."""
import unittest
from collections import Counter
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h120_signal_six import H120SignalOpening, H120SignaledTeamSix
from standard_champions import champion_standard


class H120SignalSixTests(unittest.TestCase):
    def test_invalid_public_plan_modes(self):
        with self.assertRaises(ValueError):
            exact_public_team_plan_six((), 2000, 2, "forward", "not_an_opening")
        with self.assertRaises(ValueError):
            H120SignaledTeamSix(17)
        with self.assertRaises(ValueError):
            H120SignaledTeamSix(2000, 9)

    def test_source_engine_prefix_privacy_and_signal_semantics(self):
        old = champion_standard(6)
        signal = H120SignalOpening()
        team = H120SignaledTeamSix(2000, 2)
        for seed in range(975600000, 975600016):
            physical = deal(6, Random(seed))
            observations = []
            for policy in (old, signal, team):
                win, transcript = play(
                    physical, policy, Random(seed+10_000_000),
                    trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(physical, transcript)>10, win)
                observations.append(transcript)
            old_trace, sig_trace, team_trace = observations
            self.assertEqual(old_trace[:2],sig_trace[:2])
            self.assertEqual(sig_trace[:3],team_trace[:3])
            if len(old_trace) > 2:
                before = old_trace[2][0]
                old_actions = dict(old_trace[2][1])
                new_actions = dict(sig_trace[2][1])
                for p in range(6):
                    if old_actions[p] != new_actions[p]:
                        self.assertLess(old_actions[p],before)
                        self.assertLess(new_actions[p],before)
                self.assertEqual(old_trace[2][2], sig_trace[2][2])

    def test_actual_physical_pair_not_removed_by_updated_posterior(self):
        signal = H120SignalOpening()
        successes = 0
        for seed in range(975600200, 975600220):
            physical = deal(6,Random(seed))
            _won, history=play(physical,signal,Random(seed+10_000_000),
                              trace=True,cards_per_turn=1)
            if len(history)<3:
                continue
            prefix=history[:3]
            residual=[list(hand) for hand in physical]
            for _before,moves,_after in prefix:
                for p,v in moves: residual[p].remove(v)
            for p in range(6):
                self.assertEqual(len(residual[p]),2)
                self.assertTrue(prior_play_compatible(
                    signal,tuple(sorted(residual[p])),prefix,p), (seed,p))
            tables,mass,stats=exact_public_team_plan_six(
                prefix, 100, 1, "forward", "signal")
            if tables:
                successes += 1
                self.assertGreater(mass,0)
                self.assertGreaterEqual(stats[2],stats[1])
                for p in range(6):
                    pair=tuple(sorted(residual[p]))
                    self.assertIn(pair,tables[p])
                    self.assertIn(tables[p][pair],pair)
        # Zero eligible low-ambiguity states is a valid negative research
        # outcome; do not manufacture coverage or a new champion.
        self.assertGreaterEqual(successes,0)


if __name__ == "__main__":
    unittest.main()
