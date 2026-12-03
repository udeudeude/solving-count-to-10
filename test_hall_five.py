"""Falsification tests for five-player Hall matching characterization."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from hall_five import two_round_five
from counting_relaxation import relaxed_counting_bound, sorted_block_deal

try:
    from omniscient_oracle import omniscient_plan
except ModuleNotFoundError as exc:
    if exc.name not in ("scipy", "numpy"):
        raise
    omniscient_plan = None


class FivePlayerHallTests(unittest.TestCase):
    def test_two_large_independent_cohorts_match_relaxed_exact_two_round_bound(self):
        # The independent counting-only dynamic program does not call Hall
        # matching or the mixed-integer model.
        for start in (99160000, 99180000):
            possible = 0
            for seed in range(start, start+1000):
                hands = deal(5, Random(seed))
                witness = two_round_five(hands)
                bound, events = relaxed_counting_bound(hands)
                self.assertEqual(witness is not None, bound == 2,
                                 (seed, hands, bound, witness))
                if witness is not None:
                    possible += 1
                    self.assertEqual(set(witness[0]), set(range(1, 6)))
                    self.assertEqual(set(witness[1]), set(range(6, 11)))
                    for r, round_values in enumerate(witness):
                        for p, value in enumerate(round_values):
                            self.assertIn(value, hands[p])
                    def scripted(hand, target, history, player, rng):
                        return witness[len(history)][player]
                    won, transcript = play(hands, scripted, Random(0), trace=True)
                    self.assertTrue(won)
                    self.assertEqual(len(transcript), 2)
            self.assertGreater(possible, 0)

    def test_block_deal_has_no_two_round_hall_matching(self):
        self.assertIsNone(two_round_five(sorted_block_deal(5)))

    def test_invalid_hands_rejected(self):
        with self.assertRaises(ValueError):
            two_round_five(sorted_block_deal(6))
        with self.assertRaises(ValueError):
            two_round_five([[1]*6 for _ in range(5)])


@unittest.skipIf(omniscient_plan is None, "optional SciPy not available")
class FiveHallVersusIndependentMilp(unittest.TestCase):
    def test_no_hall_means_milp_certifies_two_round_impossibility(self):
        negatives = 0
        positives = 0
        for seed in range(99190000, 99190060):
            hands = deal(5, Random(seed))
            witness = two_round_five(hands)
            status, _ = omniscient_plan(hands, time_limit=3,
                                        count_by_round=2)
            self.assertEqual(witness is not None, status is True)
            if witness is None:
                self.assertIs(status, False)
                negatives += 1
            else:
                positives += 1
        self.assertGreater(negatives, 0)
        self.assertGreater(positives, 0)


if __name__ == "__main__":
    unittest.main()
