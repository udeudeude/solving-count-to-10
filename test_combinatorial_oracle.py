"""Cross-check a pure Python exact oracle against a different MILP solver."""
import unittest
from collections import Counter
from random import Random

from combinatorial_oracle import (exact_matching_plan,
                                  _fill_from_counting_events)
from counting_relaxation import relaxed_counting_bound, sorted_block_deal
from game import deal, play

try:
    from omniscient_oracle import omniscient_plan, independent_replay
except ModuleNotFoundError as exc:
    if exc.name not in ("scipy", "numpy"):
        raise
    omniscient_plan = None


def independent_audit(hands, schedule):
    available = [Counter(h) for h in hands]
    target = 1
    progress = []
    for r, moves in enumerate(schedule):
        seats = [p for p in range(len(hands)) if r < len(hands[p])]
        assert len(seats) == len(moves)
        frequencies = Counter(moves)
        for p, value in zip(seats, moves):
            assert available[p][value] > 0
            available[p][value] -= 1
        while target <= 10 and frequencies[target] == 1:
            target += 1
        progress.append(target)
    assert all(not any(h.values()) for h in available)
    return progress


class StandardLibraryExactOracleTests(unittest.TestCase):
    def test_sorted_adversarial_certificate_and_independent_engine_replay(self):
        for n, expected in ((4, 7), (5, 6), (6, 5)):
            hands = sorted_block_deal(n)
            status, schedule, depth, nodes = exact_matching_plan(hands)
            self.assertIs(status, True)
            self.assertEqual(depth, expected)
            self.assertEqual(len(schedule), max(map(len, hands)))
            steps = independent_audit(hands, schedule)
            self.assertEqual(steps[depth-1], 11)
            if depth > 1:
                self.assertNotEqual(steps[depth-2], 11)
            def scripted(hand, target, history, player, rng):
                return schedule[len(history)][player]
            win, history = play(hands, scripted, Random(7), trace=True)
            self.assertTrue(win)
            self.assertEqual(len(history), depth)

    def test_pure_python_random_deals_across_all_three_standard_counts(self):
        for n in (4, 5, 6):
            for seed in range(99160000, 99160100):
                hands = deal(n, Random(seed))
                status, schedule, deadline, nodes = exact_matching_plan(hands)
                self.assertIs(status, True, (n, seed, status))
                lower, _ = relaxed_counting_bound(hands)
                self.assertGreaterEqual(deadline, lower)
                self.assertEqual(independent_audit(hands, schedule)[deadline-1], 11)

    def test_greedy_lower_bound_plan_can_fail_but_exact_search_recovers(self):
        seed = 99160007
        hands = deal(6, Random(seed))
        minimum, greedy_events = relaxed_counting_bound(hands)
        self.assertEqual(minimum, 2)
        self.assertIsNone(_fill_from_counting_events(hands, greedy_events))
        status, schedule, deadline, nodes = exact_matching_plan(hands)
        self.assertIs(status, True)
        self.assertEqual(deadline, 2)
        self.assertEqual(independent_audit(hands, schedule)[1], 11)

    def test_search_budget_is_unknown_not_false(self):
        status, schedule, deadline, nodes = exact_matching_plan(
            sorted_block_deal(6), node_budget=1)
        self.assertIsNone(status)
        self.assertIsNone(schedule)
        self.assertIsNone(deadline)


@unittest.skipIf(omniscient_plan is None, "optional numerical solver absent")
class IndependentMilpComparisons(unittest.TestCase):
    def test_two_distinct_exact_oracles_agree_on_adversarial_and_fresh(self):
        for n in (4, 5, 6):
            candidates = [sorted_block_deal(n)]
            candidates += [deal(n, Random(seed))
                           for seed in range(99170000, 99170018)]
            for hands in candidates:
                status, plan, earliest, _nodes = exact_matching_plan(hands)
                self.assertIs(status, True)
                feasible, witness = omniscient_plan(
                    hands, time_limit=3, count_by_round=earliest)
                self.assertIs(feasible, True)
                self.assertEqual(independent_replay(hands, plan), 11)
                self.assertEqual(independent_replay(hands, witness), 11)
                if earliest > 1:
                    prior, _ = omniscient_plan(
                        hands, time_limit=3, count_by_round=earliest-1)
                    self.assertIs(prior, False)


if __name__ == "__main__":
    unittest.main()
