"""Independent exact SIX public planner mass verification and true regression."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from exact_public_team_six import ExactPublicTeamSix, exact_public_team_plan_six
from public_team_six import public_team_plan_six
from standard_champions import champion_standard


class FrozenDevelopmentWitnessTests(unittest.TestCase):
    def test_rescues_regression_and_independent_physical_normalization(self):
        champion = champion_standard(6)
        challenger = ExactPublicTeamSix(10000, 2, "forward")
        for seed, old_expected, new_expected in (
            (945600022, False, True),
            (946600003, True, False),
            (946600006, False, True),
        ):
            initial = deal(6, Random(seed))
            old, old_history = play(initial, champion,
                                     Random(seed+10_000_000), trace=True)
            new, new_history = play(initial, challenger,
                                     Random(seed+10_000_000), trace=True)
            self.assertEqual((old, new), (old_expected, new_expected), seed)
            self.assertEqual(old_history[:3], new_history[:3])
            self.assertEqual(independent_replay(initial, old_history)>10, old)
            self.assertEqual(independent_replay(initial, new_history)>10, new)
            tables, mass, statistics = exact_public_team_plan_six(
                old_history[:3], 10000, 2, "forward")
            self.assertTrue(tables)
            self.assertGreater(mass, 0)
            self.assertGreaterEqual(statistics[2], statistics[1])
            _tables, independent_mass, _stats = public_team_plan_six(
                old_history[:3], 96, 256, 1, 16)
            self.assertEqual(mass, independent_mass, seed)
            remaining = [list(h) for h in initial]
            for _before, moves, _after in old_history[:3]:
                for player, value in moves:
                    remaining[player].remove(value)
            for player, hand in enumerate(remaining):
                typ = tuple(sorted(hand))
                self.assertIn(typ, tables[player])
                self.assertIn(tables[player][typ], hand)


if __name__ == "__main__":
    unittest.main()
