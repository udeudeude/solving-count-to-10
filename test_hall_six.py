"""Independent adversarial and numerical checks of six-player 2-round theorem."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from counting_relaxation import sorted_block_deal, relaxed_counting_bound
from combinatorial_oracle import exact_matching_plan
from hall_six import two_round_six

try:
    from omniscient_oracle import omniscient_plan
except ModuleNotFoundError as exc:
    if exc.name not in ("scipy", "numpy"):
        raise
    omniscient_plan = None


class TwoRoundSixTests(unittest.TestCase):
    def test_three_structural_categories_and_negative_witness(self):
        for seed, k in ((99700000, 6), (99700019, 5), (99700914, 4),
                        (99160345, None)):
            hands = deal(6, Random(seed))
            plan = two_round_six(hands)
            if k is None:
                self.assertIsNone(plan)
                continue
            self.assertIsNotNone(plan)
            freq = Counter(plan[0])
            achieved = 1
            while achieved <= 10 and freq[achieved] == 1:
                achieved += 1
            self.assertEqual(achieved - 1, k, seed)
            for p in range(6):
                remaining = Counter(hands[p])
                for r in range(2):
                    remaining[plan[r][p]] -= 1
                self.assertTrue(all(v >= 0 for v in remaining.values()))
            def scripted(hand, target, history, player, rng):
                return plan[len(history)][player]
            won, trace = play(hands, scripted, Random(5), trace=True)
            self.assertTrue(won)
            self.assertEqual(len(trace), 2)
            self.assertEqual(trace[-1][-1], 11)

    def test_independent_full_game_combinatorial_solver(self):
        for seed in (99160345, 99700000, 99700019, 99700914,
                     99160000, 99160007, 99160008):
            hands = deal(6, Random(seed))
            plan = two_round_six(hands)
            status, witness, minimum, _ = exact_matching_plan(hands)
            self.assertIs(status, True)
            self.assertEqual(plan is not None, minimum == 2, seed)
            if plan is None:
                self.assertGreater(minimum, 2)
            self.assertGreaterEqual(minimum, relaxed_counting_bound(hands)[0])

    def test_special_sorted_deal_and_bad_inputs(self):
        self.assertIsNone(two_round_six(sorted_block_deal(6)))
        with self.assertRaises(ValueError):
            two_round_six(deal(5, Random(12)))
        with self.assertRaises(ValueError):
            two_round_six([[1] * 5 for _ in range(6)])

    def test_broad_public_seed_replay(self):
        for seed in range(99630000, 99630300):
            hands = deal(6, Random(seed))
            plan = two_round_six(hands)
            if plan is None:
                continue
            target = 1
            for r in range(2):
                counts = Counter(plan[r])
                for p in range(6):
                    self.assertIn(plan[r][p], hands[p])
                while target <= 10 and counts[target] == 1:
                    target += 1
            self.assertEqual(target, 11)


@unittest.skipIf(omniscient_plan is None, "optional SciPy unavailable")
class IndependentIntegerProgram(unittest.TestCase):
    def test_exact_oracle_agrees_with_independent_full_model(self):
        for seed in list(range(99630100, 99630130)) + [99160345, 99700914]:
            hands = deal(6, Random(seed))
            status, _ = omniscient_plan(hands, time_limit=4,
                                       count_by_round=2)
            self.assertIsNot(status, None, seed)
            self.assertEqual(two_round_six(hands) is not None, status is True,
                             seed)


if __name__ == "__main__":
    unittest.main()
