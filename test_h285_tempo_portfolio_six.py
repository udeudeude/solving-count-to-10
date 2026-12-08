"""Independent H285 skeptical checks: STANDARD physical engine, no hidden leakage,
unchanged H196 opening, pointwise exact original-posterior dominance, replay."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six
from h285_tempo_portfolio_six import H285TempoPortfolioSix, SEEDS, GAMES


class H285SkepticalTests(unittest.TestCase):
    def test_original_one_card_and_unequal_four(self):
        expected = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}
        for n in (4, 5, 6):
            for k in range(24):
                seed = 2026865000 + 100 * n + k
                physical = deal(n, Random(seed))
                self.assertEqual(tuple(map(len, physical)), expected[n])
                won, trace = play(physical, champion_standard(n),
                                  Random(seed + 10000000), trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(physical, trace) > 10, won)
                for _before, moves, _after in trace:
                    active = [s for s, hand in enumerate(physical)
                              if len(hand) > len([1 for _, prev, _ in trace[:trace.index((_before, moves, _after))]
                                                  for p, _ in prev if p == s])]
                    self.assertEqual(len(moves), len(set(s for s, _ in moves)))
                    self.assertEqual(tuple(s for s, _ in moves), tuple(sorted(s for s, _ in moves)))

    def test_frozen_fresh_seeds(self):
        self.assertEqual(GAMES, 400)
        self.assertEqual(len(SEEDS), 2)
        self.assertGreater(SEEDS[1] - SEEDS[0], 100000)
        self.assertNotEqual(SEEDS[0], SEEDS[1])

    def test_unchanged_opening_and_original_engine(self):
        challenger = H285TempoPortfolioSix()
        for k in range(60):
            seed = 2026856000 + k
            hands = deal(6, Random(seed))
            base, old_trace = play(hands, champion_standard(6),
                                   Random(seed + 10000000), cards_per_turn=1, trace=True)
            trial, new_trace = play(hands, challenger,
                                    Random(seed + 10000000), cards_per_turn=1, trace=True)
            self.assertEqual(old_trace[:3], new_trace[:3])
            self.assertEqual(independent_replay(hands, old_trace) > 10, base)
            self.assertEqual(independent_replay(hands, new_trace) > 10, trial)
            for _target, moves, _after in new_trace:
                self.assertEqual(tuple(s for s, _ in moves), tuple(range(6)))

    def test_same_prior_and_weak_exact_score_dominance(self):
        examined = 0
        productive = 0
        for k in range(60):
            seed = 2026857000 + k
            hands = deal(6, Random(seed))
            _won, history = play(hands, champion_standard(6),
                                  Random(seed + 10000000), cards_per_turn=1, trace=True)
            if len(history) < 3:
                continue
            opening = tuple(history[:3])
            old, old_mass, old_stats = exact_public_team_plan_six(
                opening, 10000, 2, "best", "h116", "initial", "portfolio")
            new, new_mass, new_stats = exact_public_team_plan_six(
                opening, 10000, 2, "best_four", "h116", "initial", "portfolio_parity")
            self.assertEqual(bool(old), bool(new))
            self.assertEqual(old_mass, new_mass)
            if not old:
                continue
            examined += 1
            self.assertEqual(old_stats[0], new_stats[0])
            self.assertGreaterEqual(new_stats[2], old_stats[2])
            self.assertGreaterEqual(new_stats[2], new_stats[1])
            if new_stats[2] > old_stats[2]:
                productive += 1
            residual = [list(h) for h in hands]
            for _before, moves, _after in opening:
                for seat, value in moves:
                    residual[seat].remove(value)
            for seat, hand in enumerate(residual):
                own = tuple(sorted(hand))
                self.assertIn(own, old[seat])
                self.assertIn(own, new[seat])
                self.assertIn(new[seat][own], own)
        self.assertGreater(examined, 0)
        print("H285_SKEPTIC eligible", examined, "strict_posterior_gains", productive)


if __name__ == "__main__":
    unittest.main()
