"""Independent guardrails for impossible-nine beacon, 4/5/6 STANDARD rules."""
import unittest
from itertools import combinations_with_replacement
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from forbidden_opening_census import physical_weight
from nine_forbidden_beacon import NineBeacon, sender_seat
from policy_conditioned_posterior import actual_shield
from public_inference import PublicInference, audit_absences


class NineForbiddenBeaconTests(unittest.TestCase):
    def test_exact_action_support_and_certificate(self):
        for n in (5, 6):
            original = actual_shield(n)
            new = NineBeacon(original, n)
            signal_hands = total = 0
            for hand in combinations_with_replacement(range(1,11),30//n):
                if not physical_weight(hand):
                    continue
                total += physical_weight(hand)
                old = original(hand, 1, (), sender_seat(n), Random(0))
                self.assertNotEqual(old, 9, (n, hand))
                selected = new(hand, 1, (), sender_seat(n), Random(0))
                if selected == 9:
                    self.assertEqual(old, 1)
                    self.assertEqual(hand.count(1),1)
                    self.assertIn(9,hand)
                    signal_hands += physical_weight(hand)
                else:
                    self.assertEqual(selected,old)
            self.assertEqual(total,{5:593775,6:142506}[n])
            # Prior exact opening census used the identical physical weights
            # but independent action-support enumeration.
            self.assertEqual(signal_hands,{5:35055,6:13905}[n])

    def test_owner_exemption_is_mandatory_in_five(self):
        n = 5
        base = actual_shield(n)
        beac = NineBeacon(base,n)
        history = ((1,((0,2),(1,3),(2,4),(3,5),(4,9)),1),)
        self.assertEqual(
            PublicInference(5,"cycle","owner_certificate",3).owner(
                1,1,[set() for _ in range(5)],[1]*5), 1)
        hand = (1,2,10,10,8)
        self.assertEqual(base(hand,1,history,1,Random(0)),1)
        self.assertEqual(beac(hand,1,history,1,Random(0)),1)

    def test_literal_source_engine_and_sound_public_absences(self):
        for n,start in ((5,494_100_000),(6,494_200_000)):
            base = actual_shield(n)
            policy = NineBeacon(base,n)
            seen = 0
            for seed in range(start,start+100):
                physical = deal(n,Random(seed))
                won, trace = play(physical,policy,Random(seed+10_000_000),True,1)
                self.assertEqual(independent_replay(physical,trace)>10,won)
                self.assertTrue(all(len(moves)==n for _,moves,_ in trace))
                if n==5:
                    # The inherited FifthFive may sacrifice an owner-held
                    # target in round five, so the simple owner's
                    # non-target absence rule is not sound afterward.
                    # Verify the critical opening-prefix inference instead.
                    audit_absences(physical,
                        PublicInference(5,"cycle","owner_certificate",3),
                        trace[:4])
                if dict(trace[0][1])[sender_seat(n)]==9:
                    seen += 1
                    self.assertEqual(physical[sender_seat(n)].count(1),1)
                    if len(trace)>1 and trace[1][0]==1:
                        self.assertEqual(dict(trace[1][1])[sender_seat(n)],1)
                        if n==6:
                            self.assertEqual(sum(v==1 for _,v in trace[1][1]),1)
                            self.assertGreater(trace[1][2],1)
            self.assertGreater(seen,0)


if __name__=="__main__":
    unittest.main()
