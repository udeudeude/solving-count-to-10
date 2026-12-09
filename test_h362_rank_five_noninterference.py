"""Independent H362 source skeptics for physical rank-four noninterference."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, prod

from h362_rank_five_noninterference import census, cycle_only_bridge
from h355_rank_four_firebreak import first_card as older_first
from h360_five_rank_full_cover_six import allowed_values, first_card as newer_first


class H362RankFiveNoninterference(unittest.TestCase):
    def test_original_physical_multivariate_weight_per_seat(self):
        result = census()
        self.assertEqual(len(result["by_seat"]), 6)
        for row in result["by_seat"]:
            self.assertEqual(row["physical_deal_weight"], comb(30,5))
            self.assertGreater(row["changed_physical_weight"],0)
            self.assertLess(row["changed_physical_weight"], comb(30,5))
        self.assertGreater(
            result["expected_number_of_changed_first_row_seat_actions"]["numerator"],0)
        # Independently reconstructed original physical 30-card hypergeometric
        # weighting, per-seat sum over all 5-card multiset types:
        breakdown = result["decomposition"]
        self.assertEqual(breakdown["old_to_cycle_only"],254616)
        self.assertEqual(breakdown["cycle_only_to_protected_rank5"],112593)
        self.assertEqual(breakdown["total_old_to_new"],221268)

    def test_independent_rank1_through4_authorization(self):
        for hand in combinations_with_replacement(range(1, 11), 5):
            if max(Counter(hand).values()) > 3:
                continue
            for seat in range(6):
                certified = next((
                    rank for rank, nominees in (
                        (1,(0,)), (2,(1,)), (3,(2,3)), (4,(4,)))
                    if hand.count(rank) >= 2 or
                    (rank in hand and seat in nominees)), None)
                old = older_first(hand, seat, 6, "idle_cycle5")
                new = newer_first(hand, seat, "chain")
                bridge = cycle_only_bridge(hand, seat)
                if certified:
                    self.assertEqual(old, certified)
                    self.assertEqual(new, certified)
                else:
                    self.assertGreater(old,4)
                    self.assertGreater(new,4)
                    self.assertIn(new,allowed_values(hand,seat))
                self.assertEqual((old<=4), (new<=4))
                self.assertEqual((old<=4), (bridge<=4))


if __name__=="__main__":
    unittest.main()
