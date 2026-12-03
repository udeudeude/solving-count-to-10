"""Independent, exhaustive one-swap falsification and two-swap replay."""
import unittest
from collections import Counter
from random import Random

from counting_relaxation import sorted_block_deal
from game import play
from hall_five import two_round_five
from hall_six import two_round_six
from swap_distance import two_swap_distance, exchanged


class SortedBlockSwapDistanceTests(unittest.TestCase):
    def test_exhaustive_one_swap_and_independent_two_swap_game_replay(self):
        for n, expected_states in ((5, 40), (6, 77)):
            initial = sorted_block_deal(n)
            oracle = two_round_five if n == 5 else two_round_six
            unique = set()
            for p in range(n):
                for q in range(p + 1, n):
                    for i in range(len(initial[p])):
                        for j in range(len(initial[q])):
                            if initial[p][i] == initial[q][j]:
                                continue
                            mutated = [h[:] for h in initial]
                            mutated[p][i], mutated[q][j] = (
                                mutated[q][j], mutated[p][i])
                            key = tuple(tuple(sorted(h)) for h in mutated)
                            if key in unique:
                                continue
                            unique.add(key)
                            self.assertIsNone(oracle(mutated))
            self.assertEqual(len(unique), expected_states)
            result = two_swap_distance(n)
            self.assertEqual(result["status"], "distance_two")
            self.assertEqual(result["distance"], 2)
            self.assertEqual(result["one_swap_classes"], expected_states)
            self.assertEqual(result["one_swap_winnable"], 0)
            current = initial
            for move in result["witness"]:
                current = exchanged(current, move)
            self.assertEqual(current, result["hands"])
            self.assertEqual(Counter(v for h in current for v in h),
                             Counter({v: 3 for v in range(1, 11)}))
            schedule = result["plan"]
            def scripted(hand, target, history, player, rng):
                return schedule[len(history)][player]
            won, history = play(current, scripted, Random(0), trace=True)
            self.assertTrue(won)
            self.assertEqual(len(history), 2)


if __name__ == "__main__":
    unittest.main()
