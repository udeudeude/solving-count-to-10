"""H121 skepticism: source semantics, H116 posterior and causal controls."""
import unittest
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h120_signal_six import H120SignalOpening, H120SignaledTeamSix
from h121_h116_ablation_six import H121ExactChampionSix
from policy_conditioned_posterior import actual_shield
from standard_champions import champion_standard


class H121SixTests(unittest.TestCase):
    def test_bad_configurations(self):
        with self.assertRaises(ValueError):
            H121ExactChampionSix(3)
        with self.assertRaises(ValueError):
            H121ExactChampionSix(2000, 5)
        with self.assertRaises(ValueError):
            exact_public_team_plan_six((), 2000, 2, "forward", "invalid")

    def test_same_prior_opening_but_not_same_fourth_prescription(self):
        h116 = champion_standard(6)
        older = actual_shield(6)
        # H116 only intervenes at the fourth-round private two-card cut.
        for seed in range(983600000, 983600016):
            hands = deal(6, Random(seed))
            old_win, old = play(hands, older, Random(seed+10_000_000),
                                trace=True, cards_per_turn=1)
            new_win, new = play(hands, h116, Random(seed+10_000_000),
                                trace=True, cards_per_turn=1)
            self.assertEqual(old[:3], new[:3])
            self.assertEqual(independent_replay(hands, new)>10, new_win)

    def test_causal_groups_are_legal_and_publicly_coordinated(self):
        base = champion_standard(6)
        signal = H120SignalOpening()
        unsig = H121ExactChampionSix(2000)
        sigteam = H120SignaledTeamSix(2000)
        for seed in range(983600100, 983600116):
            physical = deal(6, Random(seed))
            traces = {}
            for name, policy in (("base",base),("signal",signal),
                                 ("unsig",unsig),("sigteam",sigteam)):
                win, trace = play(physical, policy, Random(seed+10_000_000),
                                  trace=True, cards_per_turn=1)
                traces[name] = trace
                self.assertEqual(independent_replay(physical, trace)>10, win)
            self.assertEqual(traces["base"][:3], traces["unsig"][:3])
            self.assertEqual(traces["signal"][:3], traces["sigteam"][:3])
            self.assertEqual(traces["base"][:2], traces["signal"][:2])
            if len(traces["base"]) > 2:
                self.assertEqual(traces["base"][2][2],
                                 traces["signal"][2][2])

    def test_experiment_runner_smoke_on_distinct_skeptic_seeds(self):
        # This also exercises the audit-only policy instance and paired runner.
        from h121_h116_ablation_six import cohort
        data = cohort(984600100, 2, audit=2)
        self.assertEqual(sorted(data), sorted((
            "h116", "unsignaled_2000", "unsignaled_10000",
            "signal_only", "signaled_2000", "signaled_10000")))
        self.assertTrue(all(len(values) == 2 for values in data.values()))

    def test_correct_h116_tables_and_physical_support(self):
        eligible = 0
        for seed in (945600022, 946600006, 973600024, 983600101):
            physical = deal(6, Random(seed))
            _win, trace = play(physical, champion_standard(6),
                               Random(seed+10_000_000),
                               trace=True, cards_per_turn=1)
            if len(trace) < 4:
                continue
            prefix = trace[:3]
            residual = [list(h) for h in physical]
            for _before, moves, _after in prefix:
                for player, value in moves:
                    residual[player].remove(value)
            tables, mass, stats = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h116")
            if not tables:
                continue
            eligible += 1
            self.assertGreater(mass, 0)
            self.assertGreaterEqual(stats[2], stats[1])
            for player, hand in enumerate(residual):
                pair = tuple(sorted(hand))
                self.assertEqual(len(pair), 2)
                self.assertTrue(prior_play_compatible(
                    champion_standard(6), pair, prefix, player))
                self.assertIn(pair, tables[player])
                self.assertIn(tables[player][pair], pair)
        self.assertGreaterEqual(eligible, 1)


if __name__ == "__main__":
    unittest.main()
