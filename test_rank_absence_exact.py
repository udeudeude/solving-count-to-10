"""Exact first-hand inference counts independently checked against
hypergeometric missing-target mass and published complete weights."""
import unittest
from math import comb
from rank_absence_exact import exact_seat, vectors


class RankedAbsenceExactTests(unittest.TestCase):
    def test_physical_weights_are_correct(self):
        for hand_size in (5,6,7,8):
            self.assertEqual(sum(weight for _,weight in vectors(hand_size)),
                             comb(30,hand_size))

    def test_all_four_player_seats_exhaustive(self):
        expected = (
            (8, 17205, 5852925, 2220075, 2220075),
            (8, 17205, 5852925, 2026407, 0),
            (7, 9240, 2035800, 653565, 0),
            (7, 9240, 2035800, 653565, 0),
        )
        for seat, row in enumerate(expected):
            self.assertEqual(exact_seat(4,seat)[:5],row)

    def test_six_and_five_target_owner_exact(self):
        # Independent first-target-owner argument: this seat has a
        # target 1 iff at least one of three distinguishable 1s appears
        # in its first hand. If none, the future playing rule must
        # reveal a different value and disclose this absence.
        for players, physical, informative in (
            (5,593775,296010),
            (6,142506,80730),
        ):
            size, _types, total, extra, missing, by_v = exact_seat(players,0)
            self.assertEqual(total,physical)
            self.assertEqual(extra,informative)
            self.assertEqual(missing,comb(27,size))
            self.assertEqual(by_v[1],missing)


if __name__ == "__main__":
    unittest.main()
