"""Independent structural and oracle tests for exact completion-depth research."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from counting_relaxation import relaxed_counting_bound, sorted_block_deal
from game import play

try:
    from omniscient_oracle import omniscient_plan, shuffled_hands, independent_replay
    from completion_depth import exact_completion_depth
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "scipy"):
        raise
    omniscient_plan = None


def independent_brute_bound(hands):
    """Distinct implementation: brute force all holders of all ten numbers."""
    supports = [tuple(p for p, h in enumerate(hands) if v in h)
                for v in range(1, 11)]
    result = 99
    for owners in product(*supports):
        recent = [0] * len(hands)
        time = 0
        for player in owners:
            time = max(time, recent[player] + 1)
            recent[player] = time
        result = min(result, time)
    return result


class CountingRelaxationTests(unittest.TestCase):
    def test_balanced_block_lower_bounds_verified_by_independent_enumerator(self):
        for n, bound in ((4, 7), (5, 6), (6, 5)):
            hands = sorted_block_deal(n)
            estimate, events = relaxed_counting_bound(hands)
            self.assertEqual(estimate, bound)
            self.assertEqual(estimate, independent_brute_bound(hands))
            self.assertEqual([v for v, _, _ in events], list(range(1, 11)))
            self.assertEqual(max(t for _, _, t in events), bound)
            self.assertEqual(len({(p, t) for _, p, t in events}), 10)
            for value, p, _t in events:
                self.assertIn(value, hands[p])

    def test_fresh_random_small_cases_against_brute_force(self):
        deck = [v for v in range(1, 11) for _ in range(3)]
        for n in (4, 5, 6):
            for seed in (99150000, 99150001, 99150002):
                cards = deck.copy()
                Random(seed).shuffle(cards)
                hands = [cards[p::n] for p in range(n)]
                d, events = relaxed_counting_bound(hands)
                self.assertEqual(d, independent_brute_bound(hands))
                self.assertEqual(len(events), 10)

    def test_invalid_deals(self):
        with self.assertRaises(ValueError):
            relaxed_counting_bound([[1]*10, [2]*10, [3]*10, []])
        with self.assertRaises(ValueError):
            sorted_block_deal(3)


@unittest.skipIf(omniscient_plan is None, "optional numerical solver absent")
class CompletionDepthTests(unittest.TestCase):
    def test_block_deals_force_7_6_5_rounds_and_have_witnesses(self):
        for n, expected in ((4, 7), (5, 6), (6, 5)):
            hands = sorted_block_deal(n)
            minimum, schedule, bound, status = exact_completion_depth(
                hands, time_limit=6.0)
            self.assertEqual((minimum, bound, status),
                             (expected, expected, "proved_minimal"))
            self.assertEqual(independent_replay(hands, schedule), 11)
            # The full omniscient play is used strictly as an external
            # scripted replay audit, never as a lawful private-hand policy.
            def scripted(hand, target, history, player, rng):
                return schedule[len(history)][player]
            win, hist = play(hands, scripted, Random(1), trace=True)
            self.assertTrue(win)
            self.assertLessEqual(len(hist), expected)
            if expected > 2:
                impossible, _ = omniscient_plan(
                    hands, time_limit=6.0, count_by_round=expected-1)
                self.assertIs(impossible, False)

    def test_deadline_witnesses_and_rare_harder_random_deals(self):
        examples = ((4, 99140667, 4), (5, 99140014, 3),
                    (6, 99140283, 3), (6, 99140871, 3))
        for n, seed, depth in examples:
            hands = shuffled_hands(n, seed)
            result, schedule, lower, status = exact_completion_depth(
                hands, time_limit=4.0)
            self.assertEqual((result, lower, status),
                             (depth, depth, "proved_minimal"))
            self.assertEqual(independent_replay(hands, schedule), 11)
            prefix_target = 1
            for moves in schedule[:depth]:
                freq = Counter(moves)
                while prefix_target <= 10 and freq[prefix_target] == 1:
                    prefix_target += 1
            self.assertEqual(prefix_target, 11)

    def test_invalid_deadlines_rejected(self):
        h = shuffled_hands(6, 99150004)
        for bad in (0, -1, 6, 2.5):
            with self.assertRaises(ValueError):
                omniscient_plan(h, count_by_round=bad)


if __name__ == "__main__":
    unittest.main()
