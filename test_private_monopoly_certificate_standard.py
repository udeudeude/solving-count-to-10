"""Independent skeptical audits for private numerical monopoly shield (H92)."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from private_monopoly_certificate_standard import (
    certificate,active_count,PrivateMonopolyShield,cohort)
from standard_champions import baseline_standard


class PrivateMonopolyCertificateTests(unittest.TestCase):
    def test_local_monopoly_and_distant_certificate(self):
        history=((1,((0,3),(1,3),(2,4),(3,4)),1),)
        self.assertEqual(certificate((3,4,5,7),1,history,4,4),
                         ("private_monopoly",3))
        self.assertEqual(certificate((3,4,5,7),1,history,4,3),
                         ("too_far",None))
        self.assertIsNone(certificate((3,4,5,7),1,history,5,4))
        self.assertIsNone(certificate((3,4,5,7),1,(),4,4))
    def test_private_monopoly_guarantees_unique_choice(self):
        # The last surviving 3 is physically in own hand; all other 3s
        # appeared publicly. No other current player can select 3.
        h=((1,((0,3),(1,3),(2,4),(3,4)),1),)
        my_hand=(3,4,6,7)
        class Tempted:
            def __call__(self,hand,target,history,player,rng):
                return 4 if 4 in hand else hand[0]
        policy=PrivateMonopolyShield(4,Tempted())
        self.assertEqual(policy(my_hand,1,h,2,Random(1)),3)
    def test_four_unequal_active_seats_correct_rounds(self):
        self.assertEqual([active_count(4,r) for r in range(8)],
                         [4,4,4,4,4,4,4,2])
        self.assertEqual([active_count(5,r) for r in range(6)],
                         [5]*6)
        self.assertEqual([active_count(6,r) for r in range(5)],
                         [6]*5)
    def test_original_source_replay_all_primary_counts(self):
        for players in (4,5,6):
            old=baseline_standard(players)
            guard=PrivateMonopolyShield(players,old)
            for offset in range(8):
                seed=524500000+players*10000+offset
                physical=deal(players,Random(seed))
                a,history_a=play(physical,old,Random(seed+10_000_000),
                                 cards_per_turn=1,trace=True)
                b,history_b=play(physical,guard,Random(seed+10_000_000),
                                 cards_per_turn=1,trace=True)
                self.assertFalse(a and not b,(players,seed))
                self.assertEqual(independent_replay(physical,history_a)>10,a)
                self.assertEqual(independent_replay(physical,history_b)>10,b)
    def test_cohort_proof_witness_audit(self):
        for players in (4,5,6):
            old,new,events=cohort(players,524800000+players*10000,12,audit=12)
            self.assertFalse(any(a and not b for a,b in zip(old,new)))
            self.assertTrue(all(key in ("private_monopoly","too_far")
                                for key in events))


if __name__=="__main__":unittest.main()
