"""Independent H234 mathematical skepticism, separate from the atlas source."""
import unittest
from collections import Counter

from h234_temporal_monopoly_atlas import (
    STARTS, active_schedule, certified_fatal_choice, cohort,
    earliest_reachable_round, private_temporal_certificate,
)


def public_spends(**ranks):
    """Construct public attributed card acts with requested rank multiplicities.

    Each record is one publicly attributed singleton rank, not private knowledge.
    This test helper is for local certificate logic, not original 30-card replays.
    """
    moves=[]
    for rank,count in ranks.items():
        for i in range(count):
            moves.append((i,int(rank)))
    return ((1,tuple(moves),1),)


class TemporalMonopolyTests(unittest.TestCase):
    def test_earliest_reach_is_optimistic_aggregate_capacity_bound(self):
        self.assertEqual(earliest_reachable_round(1,4,(4,4,2)),0)
        self.assertEqual(earliest_reachable_round(1,5,(4,4,2)),1)
        self.assertEqual(earliest_reachable_round(1,8,(4,4,2)),1)
        self.assertEqual(earliest_reachable_round(1,9,(4,4,2)),2)
        self.assertEqual(earliest_reachable_round(1,10,(4,4,2)),2)
        self.assertEqual(earliest_reachable_round(1,8,(6,6,6)),1)
        self.assertEqual(earliest_reachable_round(5,10,(4,4,2)),1)
        with self.assertRaises(ValueError):
            earliest_reachable_round(5,4,(4,4,2))

    def test_short_four_seat_two_monopolies_cannot_wait(self):
        public=public_spends(**{"8":2,"9":2})
        cert=private_temporal_certificate((8,9),1,public,(4,4,2))
        self.assertTrue(cert["impossible"])
        self.assertEqual(cert["monopolies"],(8,9))
        self.assertEqual(cert["optimistic_schedule"],((8,1,1),(9,2,2)))

    def test_three_sequential_monopolies_miss_six_player_deadline(self):
        public=public_spends(**{"8":2,"9":2,"10":2})
        cert=private_temporal_certificate((8,9,10),1,public,(6,6,6))
        self.assertTrue(cert["impossible"])
        self.assertEqual(tuple(r for _v,_e,r in
                               cert["optimistic_schedule"]),(1,2,3))

    def test_nearby_monopoly_chain_can_fit_and_predecessor_is_fatal(self):
        public=public_spends(**{"7":2,"8":2})
        cert=private_temporal_certificate((7,8),7,public,(4,4,2))
        self.assertFalse(cert["impossible"])
        self.assertEqual(tuple(r for _v,_e,r in
                               cert["optimistic_schedule"]),(0,1))
        bad=certified_fatal_choice((7,8),8,7,public,(4,4,2))
        self.assertTrue(bad["fatal"])
        self.assertTrue(bad["private_predecessor"])
        good=certified_fatal_choice((7,8),7,7,public,(4,4,2))
        self.assertFalse(good["fatal"])

    def test_last_copy_unreachable_this_round_is_fatal(self):
        public=public_spends(**{"10":2})
        bad=certified_fatal_choice((2,10),10,5,public,(4,4,2))
        self.assertTrue(bad["fatal"])
        self.assertTrue(bad["unreachable_singleton"])
        self.assertFalse(bad["private_predecessor"])

    def test_spending_one_of_two_private_copies_need_not_be_fatal(self):
        public=public_spends(**{"10":1})
        result=certified_fatal_choice((2,10,10),10,5,public,(4,4,2))
        self.assertFalse(result["fatal"])
        # Merely owning all surviving copies is NOT proof that this
        # particular early play destroys the rank.
        self.assertEqual(private_temporal_certificate(
            (2,10,10),5,public,(4,4,2))["monopolies"],(10,))

    def test_overfull_card_multiset_and_absent_action_rejected(self):
        public=public_spends(**{"10":2})
        with self.assertRaises(ValueError):
            private_temporal_certificate((10,10),1,public,(4,4,2))
        with self.assertRaises(ValueError):
            certified_fatal_choice((10,),9,1,(),(4,4,2))
        with self.assertRaises(ValueError):
            private_temporal_certificate((),1,(),(4,4,2))

    def test_public_active_schedule_respects_four_short_hands(self):
        self.assertEqual(active_schedule(((1,2,3),)*2+((4,5),)*2),
                         (4,4,2))
        self.assertEqual(active_schedule(((1,2,3),)*5),(5,5,5))
        self.assertEqual(active_schedule(((1,2,3),)*6),(6,6,6))

    def test_independent_original_deal_full_game_and_oracle_audits(self):
        # New frozen families; even tiny samples exercise entirely real
        # hands, the live champion engine, independent replay, and both
        # exhaustive hindsight oracles without a hidden-hand live oracle.
        for players in (4,5,6):
            self.assertEqual(cohort(players,STARTS[players][0],2)["games"],2)


if __name__=="__main__":
    unittest.main()
