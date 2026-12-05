"""Skeptical H128 FOUR one-card original-prior public-team validation."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h128_four_true_prior import (
    CorrectedFourTeam, advance, compatible, plan, subtract, weight_of_world,
)


class H128FourOriginalPriorTests(unittest.TestCase):
    def test_initial_deal_likelihood_matches_independent_multinomial(self):
        from math import factorial
        reference = champion_standard(4)
        for seed in range(829430000, 829430020):
            original = deal(4, Random(seed))
            _won, transcript = play(original, reference, trace=True,
                                      cards_per_turn=1)
            if len(transcript) <= 6:
                continue
            prefix = transcript[:6]
            left = [list(h) for h in original]
            for _before, moves, _after in prefix:
                for seat, value in moves:
                    left[seat].remove(value)
            hands = tuple(tuple(sorted(h)) for h in left)
            shown = Counter(v for _before, moves, _after in prefix for _, v in moves)
            pool = tuple(3 - shown[v] for v in range(1, 11))
            real = weight_of_world(prefix, hands, pool, "initial")
            initial = tuple(Counter(h) for h in original)
            independent = 1
            for value in range(1, 11):
                numerator = factorial(3)
                divisor = 1
                for seat in range(4):
                    divisor *= factorial(initial[seat][value])
                independent *= numerator // divisor
            self.assertEqual(real, independent)
            self.assertGreater(real, 0)
            break
        else:
            self.fail("No reachable six-round prefix in tested seeds")
        self.assertEqual(advance(1, (1, 2, 3, 4)), 5)
        self.assertEqual(advance(1, (1, 1, 2, 3)), 1)

    def test_original_physical_deals_are_supported_and_expected_gain_nonnegative(self):
        reference = champion_standard(4)
        new = CorrectedFourTeam(2)
        count = 0
        for seed in range(829400000, 829400030):
            physical = deal(4, Random(seed))
            won, trace = play(physical, reference, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            self.assertEqual((independent_replay(physical, trace) > 10), won)
            if len(trace) <= 6:
                continue
            count += 1
            prefix = trace[:6]
            residual = [list(h) for h in physical]
            for before, moves, after in prefix:
                self.assertEqual(tuple(p for p, v in moves), (0, 1, 2, 3))
                for p, v in moves:
                    residual[p].remove(v)
            hands = tuple(tuple(sorted(h)) for h in residual)
            self.assertEqual(tuple(map(len, hands)), (2, 2, 1, 1))
            for seat in range(4):
                self.assertTrue(compatible(prefix, seat, hands[seat], reference))
            for passes in (1, 2):
                prescriptions, stats = plan(prefix, passes, "initial")
                before, after, mass, worlds, flips = stats
                self.assertGreater(mass, 0)
                self.assertGreater(worlds, 0)
                self.assertLessEqual(before, after)
                self.assertLessEqual(after, mass)
                for seat in (0, 1):
                    self.assertIn(hands[seat], prescriptions[seat])
                    self.assertIn(prescriptions[seat][hands[seat]], hands[seat])
            future_won, future_trace = play(physical, new,
                         Random(seed + 10000000), trace=True, cards_per_turn=1)
            self.assertEqual((independent_replay(physical, future_trace) > 10),
                             future_won)
            self.assertEqual(prefix, future_trace[:6])
            for t, moves, after in future_trace:
                self.assertEqual(tuple(p for p, v in moves),
                                 (0, 1, 2, 3) if len(moves) == 4 else (0, 1))
        self.assertGreater(count, 0)

    def test_public_plan_private_lookup_and_nondisclosure(self):
        reference = champion_standard(4)
        checked = 0
        for seed in range(829410000, 829410012):
            physical = deal(4, Random(seed))
            won, history = play(physical, reference, trace=True, cards_per_turn=1)
            if len(history) <= 6:
                continue
            checked += 1
            prior = history[:6]
            a = plan(prior, 2, "initial")
            b = plan(prior, 2, "initial")
            self.assertEqual(a, b)
            for seat in (0, 1):
                private = tuple(physical[seat])
                for _before, moves, _after in prior:
                    private = list(private)
                    private.remove(dict(moves)[seat])
                    private = tuple(private)
                strategy = CorrectedFourTeam()
                one = strategy(private, prior[-1][2], prior, seat, Random(1))
                two = strategy(tuple(reversed(private)), prior[-1][2], prior,
                               seat, Random(999))
                self.assertEqual(one, two)
                self.assertIn(one, private)
        self.assertGreater(checked, 0)

    def test_invalid_configuration_and_one_card_engine(self):
        for args in ((0, "initial"), (2, "oops")):
            with self.assertRaises(ValueError):
                CorrectedFourTeam(*args)
        with self.assertRaises(ValueError):
            plan((), 2, "initial")
        self.assertIsNone(subtract((0,)*10, (1,)))


if __name__ == "__main__":
    unittest.main()
