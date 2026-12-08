"""Independent mathematical and original-engine H246 checks."""
import unittest
from collections import Counter
from random import Random
from game import play
from h246_one_round_erasure import (
    sender_action,receiver_decode,bounded_own_hands,
    verify_all_private_hands,verify_simultaneous_eligible_bound,
)


class H246Tests(unittest.TestCase):
    def test_exhaust_every_physical_private_rank_multiset(self):
        results=verify_all_private_hands()
        for p in (4,5,6):
            counts=results[p]
            self.assertGreater(counts["checked_bit_calls"],100)
            for key,value in counts.items():
                if key.endswith("_states"):
                    label=key[:-7]
                    self.assertEqual(value,counts[label+"_eligible"]+
                                     counts[label+"_erasure"])

    def test_independent_full_two_low_rank_placements(self):
        self.assertEqual(verify_simultaneous_eligible_bound(),{
            4:(57204,89700,2),5:(40150,75900,2),6:(28116,63756,2)
        })

    def test_erasure_never_spoofs_a_bit(self):
        self.assertIsNone(receiver_decode(3,3))
        self.assertIsNone(receiver_decode(10,3))
        self.assertIsNone(receiver_decode(1,2))
        with self.assertRaises(ValueError):
            sender_action((1,2,4,5),2,0)
        with self.assertRaises(ValueError):
            sender_action((1,2,4,5),3,7)
        self.assertEqual(sender_action((1,2,4,5),3,0),1)
        self.assertEqual(sender_action((1,2,4,5),3,1),2)
        self.assertEqual(sender_action((1,3,4,5),3,1),3)
        self.assertIsNone(receiver_decode(3,3))

    def test_erasure_may_spend_an_actually_useful_card(self):
        # Rank 1 is expendable; protocol forbids playing it as a null marker.
        # At target 3, rank 3 could itself be critical.
        own=(1,3,4,5)
        self.assertEqual(sender_action(own,3,0),3)
        self.assertEqual(sender_action(own,3,1),3)
        self.assertLess(1,3)
        self.assertEqual(receiver_decode(3,3),None)

    def test_complete_original_six_sender_and_erasure_public(self):
        hands=[[1,2,3,4,5],[1,6,7,8,9],[2,6,7,8,9],
               [1,3,4,5,10],[2,3,4,5,10],[6,7,8,9,10]]
        self.assertEqual(Counter(v for h in hands for v in h),
                         Counter({v:3 for v in range(1,11)}))
        for bit in (0,1):
            def scripted(hand,target,history,seat,rng):
                if len(history)==0:
                    return (3,1,2,10,10,6)[seat]
                if len(history)==1:
                    if seat in (0,1):
                        return sender_action(hand,target,bit)
                    return (0,0,6,1,2,7)[seat]
                return min(hand)
            won,history=play(hands,scripted,Random(246+bit),
                             trace=True,cards_per_turn=1)
            self.assertEqual(history[0][2],4)
            r1=dict(history[1][1])
            self.assertEqual(receiver_decode(r1[0],history[1][0]),bit)
            self.assertIsNone(receiver_decode(r1[1],history[1][0]))
            self.assertEqual(r1[0],(1,2)[bit])
            self.assertEqual(r1[1],6)


if __name__=="__main__":
    unittest.main()
