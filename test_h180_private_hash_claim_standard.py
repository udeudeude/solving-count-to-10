"""H180 skepticism: all three ORIGINAL one-card STANDARD games."""
import unittest
from random import Random

from game import deal
from h180_private_hash_claim_standard import HashClaimOpening, MODES, cohort
from h179_rank_one_topology_standard import exact_stochastic_claim


class H180Tests(unittest.TestCase):
    def test_hash_only_own_hand_and_public_contract(self):
        for players in (4,5,6):
            policy=HashClaimOpening(players,"optimal_spare")
            for k in range(40):
                hands=deal(players,Random(999100000+players*10000+k))
                for seat,hand in enumerate(hands):
                    self.assertEqual(policy.wants_one(tuple(hand),seat),
                                     policy.wants_one(tuple(reversed(hand)),seat))
                    choice=policy(tuple(hand),1,(),seat,Random(0))
                    self.assertIn(choice,hand)
                self.assertEqual(policy.p,
                    exact_stochastic_claim(players)["optimal_local_claim_probability"])

    def test_all_claim_and_one_designated_seat(self):
        for players in (4,5,6):
            hands=deal(players,Random(999200000+players))
            all_claim=HashClaimOpening(players,"all_claim")
            designated=HashClaimOpening(players,"seat_zero")
            for seat,hand in enumerate(hands):
                if 1 in hand:
                    self.assertEqual(all_claim(tuple(hand),1,(),seat,Random(0)),1)
                    self.assertEqual(
                        designated(tuple(hand),1,(),seat,Random(0))==1,seat==0)

    def test_short_original_replays_and_feasibility_bounds(self):
        for players in (4,5,6):
            with self.subTest(players=players):
                outcomes=cohort(players,999300000+players*1000,2,audit=2)
                self.assertEqual(set(outcomes),{"champion",*MODES})
                self.assertTrue(all(len(v)==2 for v in outcomes.values()))


if __name__=="__main__":
    unittest.main()
