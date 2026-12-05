"""Skeptical certificate checks for no-sentinel forbidden 10 under real advanced opening."""
from itertools import combinations_with_replacement
from random import Random
import unittest

from policy_conditioned_posterior import actual_shield
from public_inference import PublicInference
from forbidden_opening_beacon import (
    ForbiddenOpeningBeacon, sender_seat, cohort)
from game import deal,play
from final_round_reservation import independent_replay


class ForbiddenOpeningBeaconTests(unittest.TestCase):
    def test_sender_is_not_five_target_owner(self):
        self.assertEqual(sender_seat(5),1)
        self.assertEqual(sender_seat(6),0)
        pi=PublicInference(5,"cycle","owner_certificate",3)
        self.assertEqual(pi.owner(1,0,[set() for _ in range(5)],[0]*5),0)

    def test_exhaustive_five_six_no_natural_ten_and_positive_certificate(self):
        for n in (5,6):
            ref=actual_shield(n)
            seat=sender_seat(n)
            beacon=ForbiddenOpeningBeacon(ref,n)
            observed_signal=0
            for hand in combinations_with_replacement(range(1,11),30//n):
                if any(hand.count(v)>3 for v in range(1,11)):
                    continue
                natural=ref(hand,1,(),seat,Random(0))
                self.assertNotEqual(natural,10, (n,seat,hand))
                chosen=beacon(hand,1,(),seat,Random(0))
                if chosen==10:
                    observed_signal+=1
                    self.assertEqual(natural,1)
                    self.assertEqual(hand.count(1),1)
                    self.assertIn(10,hand)
                else:
                    self.assertEqual(chosen,natural)
            self.assertGreater(observed_signal,0)

    def test_source_engine_one_card_beacon(self):
        for n,start in ((5,490_500_000),(6,490_600_000)):
            strategy=ForbiddenOpeningBeacon(actual_shield(n),n)
            for seed in range(start,start+20):
                physical=deal(n,Random(seed))
                won,trace=play(physical,strategy,Random(seed+10_000_000),True,1)
                self.assertEqual(independent_replay(physical,trace)>10,won)
                self.assertTrue(all(len(moves)==n for _,moves,_ in trace))
                if dict(trace[0][1])[sender_seat(n)]==10:
                    self.assertEqual(physical[sender_seat(n)].count(1),1)
                    if len(trace)>1 and trace[1][0]==1:
                        self.assertEqual(dict(trace[1][1])[sender_seat(n)],1)
                        self.assertEqual(sum(v==1 for _,v in trace[1][1]),1)


if __name__=="__main__":
    unittest.main()
