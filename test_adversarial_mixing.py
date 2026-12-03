"""Adversarial cross-seat mixing preserves each deal and seeded paths."""
import unittest
from collections import Counter

from adversarial_mixing import CHECKPOINTS, swap_path, run
from counting_relaxation import sorted_block_deal
from hall_five import two_round_five
from hall_six import two_round_six


class SwapExperimentTests(unittest.TestCase):
    def test_trajectory_invariants_and_reproducibility(self):
        total = Counter({v: 3 for v in range(1, 11)})
        for n in (5, 6):
            before = list(swap_path(n, 99500001))
            after = list(swap_path(n, 99500001))
            self.assertEqual(before, after)
            self.assertEqual(before[0][1], tuple(tuple(h) for h in sorted_block_deal(n)))
            for t, hands in before:
                self.assertEqual(Counter(v for hand in hands for v in hand), total)
                self.assertEqual(sorted(map(len, hands)),
                                 [30 // n] * n if n == 5 else [5] * 6)
            self.assertEqual(tuple(t for t, _ in before), CHECKPOINTS)

    def test_both_oracles_operate_on_each_legal_snapshot(self):
        for n in (5, 6):
            for t, hands in swap_path(n, 99500123):
                oracle = two_round_five if n == 5 else two_round_six
                schedule = oracle(hands)
                if schedule is not None:
                    self.assertEqual(len(schedule), 2)
                    self.assertEqual(len(schedule[0]), n)
                    self.assertEqual(len(schedule[1]), n)

    def test_small_predeclared_experiment(self):
        counts = run(99501000, trials=40)
        for n in (5, 6):
            self.assertEqual(counts[n][0], 0)
            self.assertGreater(counts[n][32], counts[n][2])


if __name__ == "__main__":
    unittest.main()
