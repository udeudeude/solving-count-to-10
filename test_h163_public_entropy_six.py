"""Skeptical H163 replay and independently checked entropy chain rules."""
import unittest
from math import log2
from random import Random

from game import deal, play
from h150_fanout_prefix_ceiling import opening_only
from h163_public_entropy_six import (
    REFERENCES, LIVE, entropy_profile, private_entropy, inspect_deal,
)


class H163Skeptic(unittest.TestCase):
    def test_original_engine_public_opening_and_real_private_support(self):
        for seed in range(953600000, 953600008):
            hands = deal(6, Random(seed))
            self.assertEqual([len(x) for x in hands], [5]*6)
            for name in ("H126", "H155"):
                _target, public, left = opening_only(hands, 6, REFERENCES[name]())
                _won, hist = play(hands, LIVE[name](), trace=True, cards_per_turn=1)
                self.assertEqual(hist[:len(public)], public)
                for _before, moves, _after in hist:
                    self.assertEqual(tuple(p for p, _v in moves), tuple(range(6)))
                if len(public) != 3 or public[-1][2] > 10:
                    continue
                p = entropy_profile(public, name)
                if p["status"] != "measured":
                    continue
                for seat in range(6):
                    self.assertGreaterEqual(
                        p["marginal_mass"][seat].get(tuple(sorted(left[seat])), 0), 1)
                    self.assertGreaterEqual(private_entropy(p, seat, left[seat]), -1e-8)
                self.assertLessEqual(p["world_entropy"], log2(p["worlds"])+1e-7)

    def test_independent_shannon_chain_rule_per_seat(self):
        tested = 0
        for seed in range(953600120, 953600145):
            hands = deal(6, Random(seed))
            for name in ("H126", "H155"):
                _target, history, _left = opening_only(hands, 6, REFERENCES[name]())
                if len(history) != 3 or history[-1][2] > 10:
                    continue
                p = entropy_profile(history, name)
                if p["status"] != "measured":
                    continue
                total = p["mass"]
                for seat in range(6):
                    self.assertEqual(sum(p["marginal_mass"][seat].values()), total)
                    independent_mean = sum(
                        mass / total * private_entropy(p, seat, pair)
                        for pair, mass in p["marginal_mass"][seat].items())
                    self.assertAlmostEqual(independent_mean, p["private_mean"][seat],
                                           places=7)
                tested += 1
        self.assertGreater(tested, 0)

    def test_invalid_and_different_realizations(self):
        with self.assertRaises(ValueError):
            entropy_profile((), "H126")
        with self.assertRaises(ValueError):
            entropy_profile(((1, (), 1),)*3, "H126")
        with self.assertRaises(ValueError):
            entropy_profile((), "invented")
        for seed in range(953600025, 953600035):
            result = inspect_deal(seed)
            self.assertEqual(set(result), {"H126", "H155"})
            for name in result:
                self.assertIn(result[name]["status"], 
                              ("won","dead","over_cap","measured"))

if __name__ == "__main__":
    unittest.main()
