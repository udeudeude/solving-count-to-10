"""Independent skeptical H517 original physical and deliberate archive-tamper tests."""
import copy
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h517_independent_h514_opening_audit import (
    BLOCKS, MODES, independent_moves, independent_count, load_archive,
    verify_archive_counts, verify_one
)


class H517IndependentAuditorTests(unittest.TestCase):
    def test_six_exact_original_cohorts_and_all_per_seed_flags(self):
        x = load_archive()
        self.assertEqual(len(x["cohorts"]), 6)
        for c in x["cohorts"]:
            verify_archive_counts(c)
            self.assertEqual(c["games"], 500)
        self.assertEqual(sum(len(bytes.fromhex(c["flags_hex"][m]))
                             for c in x["cohorts"] for m in MODES),
                         6 * 500 * len(MODES))

    def test_own_card_and_original_game_replay(self):
        for n in (4, 5, 6):
            seed = 20409890000 + n
            hands = deal(n, Random(seed))
            for mode in MODES:
                moves = independent_moves(hands, n, seed, mode)
                self.assertTrue(all(v in hands[s] for s, v in moves))
                score = independent_count(hands, moves)
                def fixed_own(hand, target, history, seat, rng):
                    return moves[seat][1] if not history else min(hand)
                won, history = play(hands, fixed_own, Random(3), trace=True)
                self.assertEqual(history[0][1], moves)
                self.assertEqual(history[0][2], score["target_after"])
                self.assertTrue(won or len(history) == (7 if n == 4
                                                       else 30 // n))

    def test_completely_independent_first_three_archived_positions(self):
        x = load_archive()
        for c in x["cohorts"]:
            z = verify_one(c, 3)
            self.assertEqual(z["replayed"], 3)
            self.assertTrue(z["winner_flags_all_modes_match"])

    def test_corrupt_binary_archive_rejected(self):
        c = copy.deepcopy(load_archive()["cohorts"][0])
        s = c["flags_hex"]["champion"]
        c["flags_hex"]["champion"] = ("02" if s[:2] == "01" else "01") + s[2:]
        with self.assertRaises(AssertionError):
            verify_archive_counts(c)

    def test_archive_seed_corruption_rejected(self):
        c = copy.deepcopy(load_archive()["cohorts"][0])
        c["start"] += 1
        with self.assertRaises(AssertionError):
            verify_archive_counts(c)

    def test_original_30_card_invariant(self):
        for n in (4, 5, 6):
            hands = deal(n, Random(BLOCKS[n][0]))
            self.assertEqual(Counter(r for h in hands for r in h),
                             Counter({r: 3 for r in range(1, 11)}))


if __name__ == "__main__":
    unittest.main()
