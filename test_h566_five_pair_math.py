"""Skeptical H566 proof checks against the ORIGINAL physical game engine."""
import unittest
from collections import Counter
from fractions import Fraction
from random import Random

from game import deal, play
from h566_five_pair_math import (
    ADJACENT_PAIRS, SEAM_OBSTRUCTIONS, pair_rows, best_row_order,
    forbidden_monopoly_witnesses, count_disjoint_seam_sets,
    exact_bad_staircase_probability, original_sample)

# Three *actual* five-player original deck partitions, each having no
# rigid pair-staircase solution but having a physical six-row rainbow win.
# These are open-hands offline witnesses, NOT legal playable policies.
WITNESSES = {
    "MANDATORY_SEAM_COLLISION": (
        [[5,9,2,3,9,2], [4,3,1,8,8,10], [10,1,3,2,5,10],
         [6,6,7,7,6,7], [8,9,4,1,4,5]],
        [[5,1,2,6,4], [2,4,3,6,1], [2,8,10,7,5],
         [3,10,5,6,9], [9,3,1,7,8], [9,8,10,7,4]],
    ),
    "STRANDED_SEAT": (
        [[1,1,1,4,4,4], [8,2,10,6,5,5], [3,3,7,7,8,9],
         [10,9,7,2,5,2], [6,10,9,8,3,6]],
        [[1,8,9,2,3], [4,6,3,5,10], [4,5,8,2,6],
         [1,2,3,7,6], [1,10,7,9,8], [4,5,7,10,9]],
    ),
    "GLOBAL_RESOURCE_OBSTRUCTION": (
        [[4,4,4,8,8,8], [6,7,2,10,1,1], [10,10,2,5,1,6],
         [3,9,3,3,9,9], [5,5,6,2,7,7]],
        [[8,6,5,3,2], [4,10,1,3,7], [8,1,2,3,7],
         [4,2,6,9,5], [4,1,10,9,6], [8,7,10,9,5]],
    ),
}


class H566Mathematics(unittest.TestCase):
    def test_exact_combinatorial_probability(self):
        self.assertEqual(count_disjoint_seam_sets(), (1,8,22,24,9))
        self.assertEqual(exact_bad_staircase_probability(),
                         Fraction(256506093533, 3807983798859240))
        self.assertEqual(len(SEAM_OBSTRUCTIONS), 8)
        self.assertEqual(len(set(row[2] for row in SEAM_OBSTRUCTIONS)), 8)

    def test_each_explicit_winning_deal_against_game_engine(self):
        for name, (hands, rows) in WITNESSES.items():
            with self.subTest(name=name):
                self.assertEqual(Counter(r for h in hands for r in h),
                                 Counter({r:3 for r in range(1,11)}))
                for seat in range(5):
                    self.assertEqual(Counter(row[seat] for row in rows),
                                     Counter(hands[seat]))
                for row in rows:
                    self.assertEqual(len(set(row)), 5)
                def scripted(hand, target, history, player, rng):
                    return rows[len(history)][player]
                won, history = play(hands, scripted, Random(17), trace=True,
                                    cards_per_turn=1)
                self.assertTrue(won)
                self.assertLessEqual(len(history), 6)

    def test_local_obstruction_witnesses(self):
        mandatory, _ = WITNESSES["MANDATORY_SEAM_COLLISION"]
        stranded, _ = WITNESSES["STRANDED_SEAT"]
        global_obstruction, _ = WITNESSES["GLOBAL_RESOURCE_OBSTRUCTION"]
        self.assertIn((3,"mandatory_collide",3,(6,7)),
                      forbidden_monopoly_witnesses(mandatory))
        self.assertIn((0,"no_legal_card",1,(1,4)),
                      forbidden_monopoly_witnesses(stranded))
        self.assertEqual(forbidden_monopoly_witnesses(global_obstruction), [])

    def test_universal_group_colorings_original_deals(self):
        for seed in range(20601233000,20601234000):
            hands = deal(5,Random(seed))
            rows = pair_rows(hands)
            self.assertEqual(len(rows),6)
            for row in rows:
                self.assertEqual(len(set(row)), 5)
                self.assertEqual(
                    sorted((v-1)//2 for v in row), list(range(5)))
            for seat in range(5):
                self.assertEqual(Counter(row[seat] for row in rows),
                                 Counter(hands[seat]))
            target, ordered = best_row_order(rows)
            def scripted(hand, target, history, player, rng):
                return ordered[len(history)][player]
            win, history = play(hands, scripted, Random(seed), trace=True,
                                cards_per_turn=1)
            self.assertEqual(win, target > 10)
            self.assertLessEqual(len(history), 6)

    def test_frozen_descriptive_baseline(self):
        # One arbitrary proper coloring and an EXACT optimal permutation
        # of just those fixed six rows, not a full-game winning oracle.
        self.assertEqual(
            original_sample(games=10000, seed=20601233000),
            {"games":10000, "wins_after_fixed_row_reorder":5922,
             "rigid_staircase_forbidden_motifs":2})


if __name__ == "__main__":
    unittest.main()
