"""Skeptical independent exact checks for H349 safety covering limits."""
import unittest
from itertools import combinations_with_replacement
from collections import Counter

from h349_universal_chart_covering import (
    CAPS,FOUR,FIVE,SIX_ONE,SIX_TWO,CHARTS,
    required_permissions,capacity_obstruction,witness_failure,safe_cards,
    audit_chart,run,
)


class H349Skeptic(unittest.TestCase):
    def test_all_primary_count_single_nominee_capacity_thresholds(self):
        expected={4:10,5:8,6:5}
        for n,maximum in expected.items():
            self.assertFalse(capacity_obstruction(n,maximum,1)
                             ["impossible_if_positive"])
            if maximum<10:
                self.assertTrue(capacity_obstruction(n,maximum+1,1)
                                ["impossible_if_positive"])
        self.assertEqual(required_permissions(CAPS[4],10),(3,3,4,4))
        self.assertEqual(required_permissions(CAPS[5],8),(3,)*5)
        self.assertEqual(required_permissions(CAPS[6],6),(2,)*6)
        self.assertEqual(capacity_obstruction(6,6,1)["min_required_incidence"],12)
        self.assertEqual(capacity_obstruction(6,6,1)["max_available_incidence"],11)
        self.assertEqual(capacity_obstruction(6,6,2)["max_available_incidence"],12)
        self.assertEqual(capacity_obstruction(5,9,1)["min_required_incidence"],20)
        self.assertEqual(capacity_obstruction(5,9,1)["max_available_incidence"],17)

    def test_frozen_original_charts_are_constructively_covering(self):
        for name,(players,chart) in CHARTS.items():
            result=audit_chart(players,chart)
            self.assertTrue(result["all_physical_hands_certified"],name)
            self.assertEqual(result["ranks_protected"],len(chart))
            self.assertIsNone(witness_failure(players,chart))
        self.assertEqual(audit_chart(5,FIVE)
                         ["authorized_rank_counts_per_seat"],(3,)*5)
        self.assertEqual(audit_chart(6,SIX_TWO)
                         ["authorized_rank_counts_per_seat"],(2,)*6)

    def test_single_nominee_six_rank_six_protection_has_specific_failure(self):
        invalid=((0,),)+SIX_TWO[1:]
        bad=witness_failure(6,invalid)
        self.assertIsNotNone(bad)
        seat,hand=bad
        self.assertEqual(len(hand),5)
        self.assertEqual(len(set(hand)),5)
        self.assertFalse(safe_cards(hand,seat,invalid))
        self.assertIsNone(witness_failure(6,SIX_ONE))
        # Every distinct prohibited combination is physically possible:
        # each of its 5 cards belongs to a rank with 3 copies total.

    def test_exhaustive_original_multiset_counts_against_external_coefficients(self):
        result=run()
        self.assertEqual(result["FOUR_all_ten"]
                         ["original_private_hand_types_exhaustively_covered"],52890)
        self.assertEqual(result["FIVE_eight"]
                         ["original_private_hand_types_exhaustively_covered"],22275)
        self.assertEqual(result["SIX_five_one_rank1_nominee"]
                         ["original_private_hand_types_exhaustively_covered"],11412)


if __name__=="__main__":
    unittest.main()
