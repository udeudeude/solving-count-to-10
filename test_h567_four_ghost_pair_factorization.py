"""Independent skeptical H567 four-player ghost-matching and actual engine checks."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from h567_four_ghost_pair_factorization import (
    pair_separated_rows, best_row_order, original_deal,
    TWO_SEAM_HUDDLE, TWO_SEAM_RAINBOW_WIN, sample_original)


class H567GhostFour(unittest.TestCase):
    def test_all_original_deals_replay_engine(self):
        for seed in range(20601250000, 20601252000):
            hands = deal(4, Random(seed))
            self.assertEqual(hands, original_deal(seed))
            rows, unused, ghost = pair_separated_rows(hands)
            self.assertEqual(len(rows), 7)
            self.assertEqual(len(ghost), 7)
            self.assertEqual(sorted(Counter(ghost).values()),
                             sorted([1 + ((rank-1)//2 == group)
                                     * sum((rank-1)//2 == group
                                           for rank in unused)
                                     for group in range(5)
                                     for rank in []]) if False else
                             sorted([1 + sum((rank-1)//2 == group for rank in unused)
                                     for group in range(5)]))
            for row in rows:
                self.assertEqual(len(row), 4)
                self.assertEqual(len(set(row)), 4)
                self.assertEqual(len({(rank-1)//2 for rank in row}), 4)
            for seat in range(4):
                played = Counter(row[seat] for row in rows)
                expected = Counter(hands[seat])
                if seat < 2:
                    expected[unused[seat]] -= 1
                self.assertEqual(played, +expected)
            target, order = best_row_order(rows)
            def script(hand, current, history, player, rng):
                return order[len(history)][player]
            won, public = play(hands, script, Random(seed), trace=True,
                               cards_per_turn=1)
            self.assertEqual(won, target == 11)
            self.assertLessEqual(len(public), 7)

    def test_two_seam_defeats_group_template_but_real_game_wins(self):
        hands = TWO_SEAM_HUDDLE
        rows = TWO_SEAM_RAINBOW_WIN
        self.assertEqual(Counter(x for hand in hands for x in hand),
                         Counter({r:3 for r in range(1,11)}))
        self.assertEqual([len(h) for h in hands], [8,8,7,7])
        for seat in range(4):
            counts = Counter(row[seat] for row in rows)
            self.assertLessEqual(counts.total(), len(hands[seat]))
            for rank, count in counts.items():
                self.assertLessEqual(count, hands[seat].count(rank))
        for row in rows:
            self.assertEqual(len(set(row)), 4)
        # Both consecutive-rank SEAMS (2,3) and (6,7) have monopoly owner
        # seats; each seam forces a strict chronological row boundary.
        for rank1, rank2, seat in ((2,3,0),(6,7,1)):
            self.assertEqual(
                [s for s,h in enumerate(hands) if rank1 in h], [seat])
            self.assertEqual(
                [s for s,h in enumerate(hands) if rank2 in h], [seat])
        def script(hand, current, history, player, rng):
            return rows[len(history)][player]
        win, trace = play(hands, script, Random(0), trace=True,
                          cards_per_turn=1)
        self.assertTrue(win)
        self.assertEqual(len(trace), 7)
        pair_rows, unused, missing = pair_separated_rows(hands)
        self.assertLess(best_row_order(pair_rows)[0], 11)
        # Stronger human theorem: FIVE internal pair boundaries + TWO
        # monopoly seams = SEVEN strict rank-to-rank time increments;
        # seven rows permit just SIX. Therefore NO pair-separated winner
        # exists, regardless of the ghost matching choices.

    def test_frozen_descriptive_baseline(self):
        self.assertEqual(sample_original(),
                         {"games":10000, "wins_after_fixed_row_reorder":6354})


if __name__ == "__main__":
    unittest.main()
