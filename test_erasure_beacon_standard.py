"""Exact zero-error sender/receiver and original one-card checks."""
from itertools import combinations_with_replacement
from random import Random
import unittest

from erasure_beacon_standard import ErasureBeacon,decode,cohort
from game import deal,play,lowest
from final_round_reservation import independent_replay


class ErasureBeaconTests(unittest.TestCase):
    def test_no_false_codeword_on_all_four_card_multisets(self):
        for hand in combinations_with_replacement(range(1,11),4):
            if max(hand.count(1),hand.count(2))>3:
                continue
            for target in (3,4,8):
                policy=ErasureBeacon(lowest,5,0,1,6)
                h=((1,((0,1),(1,2),(2,4),(3,5),(4,7)),target),)
                old=min(hand)
                chosen=policy(hand,target,h,0,Random(9))
                self.assertIn(chosen,hand)
                expect=(1 in hand and 2 in hand and old<target)
                # Codewords occur only when the private sender holds both.
                self.assertEqual(chosen in (1,2),expect,
                                 (hand,target,chosen))
                if expect:
                    self.assertEqual(chosen,1 if 6 in hand else 2)

    def test_short_hand_and_early_target_cannot_be_decoded(self):
        history=((1,((0,1),(1,2),(2,3),(3,4),(4,5),(5,6)),3),
                 (3,((0,1),(1,7),(2,8),(3,9),(4,10),(5,6)),3),
                 (3,((0,2),(1,3),(2,4),(3,5),(4,6),(5,7)),3))
        self.assertEqual(decode(history,6,0,1),1)
        self.assertIsNone(decode(history,6,0,2)) # SIX seat has three cards
        self.assertIsNone(decode(history,6,0,3))
        changed=((1,history[0][1],2),(2,history[1][1],2))
        self.assertIsNone(decode(changed,6,0,1))

    def test_local_sender_legal_for_physical_deals(self):
        for n in (4,5,6):
            stats=cohort(n,482_000_000+n*1000,10,audit=10)
            self.assertEqual(stats["all_deals"]+stats["won_before_beacon"],10)
            self.assertEqual(stats["sent_bits"]+stats["erasures"],
                             stats["all_deals"])
            self.assertEqual(stats["sent_zero"]+stats["sent_one"],
                             stats["sent_bits"])
            self.assertLessEqual(stats["changed_immediate_progress"],
                                 stats["replaced_false_codeword_with_sentinel"])


if __name__=="__main__":
    unittest.main()
