"""H284 skeptical tests: exact Hall criterion, representative search, original replay."""
from collections import Counter
from itertools import product
from random import Random
import unittest

from game import deal, play
from final_round_reservation import independent_replay
from h284_pair_hall_six import (PAIRS, fill_remainder, solve_exact,
                                original_six, scenario)


class H284Tests(unittest.TestCase):
    def test_independent_hall_exhaustive_abstract_seats(self):
        # Independently exhaustive residual ban patterns for up to 5 open rounds.
        from itertools import permutations
        for m in range(1, 6):
            for forbids in product(range(m), repeat=m):
                brute = any(all(t != forbids[i] for i, t in enumerate(p))
                            for p in permutations(range(m)))
                hall = not all(x == forbids[0] for x in forbids)
                self.assertEqual(brute, hall, (m, forbids))

    def test_exact_original_engine_and_independent_replay(self):
        for mode in ('uniform_a', 'cluster_a'):
            for k in range(500):
                hands = scenario(mode, 4100000000 + k)
                order, stats = solve_exact(hands)
                self.assertIsNotNone(order, (mode, k, hands, stats))
                self.assertEqual(tuple(map(len, order)), (5,) * 6)
                for j, (a, b) in enumerate(PAIRS):
                    observed = Counter(row[j] for row in order)
                    self.assertEqual((observed[a], observed[b]), (1, 1))
                def hindsight_only(hand, target, history, seat, rng):
                    return order[seat][len(history)]
                won, trace = play(hands, hindsight_only, Random(17),
                                  trace=True, cards_per_turn=1)
                self.assertTrue(won)
                self.assertLessEqual(len(trace), 5)
                self.assertEqual(independent_replay(hands, trace), 11)
                self.assertTrue(all(step[2] >= 2*i + 3
                                    for i, step in enumerate(trace)))

    def test_forced_three_nominations_defeats_public_equal_load_heuristic(self):
        hands = [[2,1,1,1,3], [3,3,6,6,6], [7,7,7,8,8],
                 [8,5,5,5,10], [10,10,9,9,9], [4,4,4,2,2]]
        order, stats = solve_exact(hands)
        self.assertIsNotNone(order)
        self.assertEqual([order[3][j] for j in (2, 3, 4)], [5, 8, 10])
        # Seat3 is FORCED to own ranks 5,8,10 at the prescribed rounds.

    def test_hall_check_matches_independent_matching_for_all_representatives(self):
        from itertools import product as cross
        for seed in range(60):
            hands = deal(6, Random(4500000000 + seed))
            opts = []
            for a, b in PAIRS:
                opts.append([(x, y) for x, h in enumerate(hands) if a in h
                             for y, g in enumerate(hands) if y != x and b in g])
            for reps in cross(*opts):
                counts = [[sum((v-1)//2 == j for v in h) for j in range(5)]
                          for h in hands]
                assigned = [[0]*5 for _ in range(6)]
                for j, (x, y) in enumerate(reps):
                    assigned[x][j] = assigned[y][j] = 1
                hall = True
                for seat in range(6):
                    residual = 5 - sum(assigned[seat])
                    if residual and any(not assigned[seat][j] and
                                        counts[seat][j] == residual for j in range(5)):
                        hall = False
                matching = fill_remainder(hands, reps) is not None
                self.assertEqual(hall, matching, (hands, reps))

    def test_invalid_partition_rejected(self):
        hands = deal(6, Random(22))
        hands[0][0] = 23
        with self.assertRaises(ValueError):
            original_six(hands)


if __name__ == '__main__':
    unittest.main()
