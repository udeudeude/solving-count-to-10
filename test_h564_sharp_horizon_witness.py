"""H564 skeptical proof check: independent pigeonhole intervals and actual engine replay."""
from collections import Counter
from random import Random
import unittest

from game import play
from h564_sharp_horizon_witness import (
    INTERVALS, WINNING_ROWS, clustered_deal, verify_lower_bound,
    verify_winning_rows
)


class SharpTimeHorizonTests(unittest.TestCase):
    def test_all_original_physical_deals_and_sharp_cut_certificates(self):
        for n in (4, 5, 6):
            hands = clustered_deal(n)
            self.assertEqual(
                Counter(card for hand in hands for card in hand),
                Counter({rank: 3 for rank in range(1, 11)}))
            self.assertEqual(tuple(map(len, hands)),
                             (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
            intervals = INTERVALS[n]
            self.assertEqual(len(intervals), len(WINNING_ROWS[n]) - 1)
            cuts_seen = set()
            for lo, hi in intervals:
                owners = set()
                for rank in range(lo, hi + 1):
                    for seat, hand in enumerate(hands):
                        if rank in hand:
                            owners.add(seat)
                self.assertLess(len(owners), hi - lo + 1)
                cuts = set(range(lo, hi))
                self.assertFalse(cuts & cuts_seen)
                cuts_seen.update(cuts)
            self.assertEqual(verify_lower_bound(n)["round_lower_bound"],
                             len(WINNING_ROWS[n]))

    def test_independent_physical_replay_and_counted_rank_timestamps(self):
        for n, rows in WINNING_ROWS.items():
            hands = clustered_deal(n)
            consumed = [[] for _ in range(n)]
            target = 1
            timestamps = {}
            for i, row in enumerate(rows, start=1):
                self.assertEqual(len(set(row)), n)
                for seat, rank in enumerate(row):
                    consumed[seat].append(rank)
                counts = Counter(row)
                while target <= 10 and counts[target] == 1:
                    timestamps[target] = i
                    target += 1
            self.assertEqual(target, 11)
            self.assertEqual(set(timestamps), set(range(1, 11)))
            self.assertEqual(max(timestamps.values()), len(rows))
            for seat, used in enumerate(consumed):
                available = Counter(hands[seat])
                for rank in used:
                    self.assertGreater(available[rank], 0)
                    available[rank] -= 1
                self.assertEqual(sum(available.values()),
                                 1 if n == 4 and seat < 2 else 0)
            # Every disjoint pigeonhole interval must force at least one
            # strict increase of the actual first-counted rank time.
            for lo, hi in INTERVALS[n]:
                self.assertLess(timestamps[lo], timestamps[hi])

            def oracle(hand, t, history, seat, rng):
                self.assertLess(len(history), len(rows))
                return rows[len(history)][seat]
            won, history = play(hands, oracle, Random(0), trace=True)
            self.assertTrue(won)
            self.assertEqual(len(history), len(rows))
            self.assertEqual(verify_winning_rows(n)["minimum_rounds_proved"],
                             len(rows))


if __name__ == "__main__":
    unittest.main()
