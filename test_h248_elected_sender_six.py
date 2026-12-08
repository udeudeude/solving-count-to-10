"""Skeptical H248 checks: private/legal one-card election, erasures, posterior."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from final_round_reservation import independent_replay
from h248_elected_sender_six import (
    public_sender, public_receiver, H248Opening, H248CoherentSix,
    audit, paired_exact_p, STARTS,
)
from h246_one_round_erasure import receiver_decode
from standard_champions import champion_standard


class H248Tests(unittest.TestCase):
    def test_public_role_uses_only_first_round_attribution(self):
        hist = ((1, ((0, 1), (1, 2), (2, 9), (3, 3),
                     (4, 1), (5, 4)), 3),)
        self.assertEqual(public_sender(hist), 2)
        self.assertEqual(public_receiver(hist), 3)
        self.assertIsNone(public_sender(()))
        self.assertEqual(public_sender(((1, tuple((i, 1 if i%2 else 2)
                                                for i in range(6)), 1),)), None)

    def test_elected_sender_outputs_correct_erasures_and_bits(self):
        # First-round attribution, no private eligibility disclosed.
        row = (1, ((0, 1), (1, 2), (2, 8), (3, 7),
                    (4, 4), (5, 6)), 3)
        opening = H248Opening()
        self.assertEqual(public_sender((row,)), 2)
        for hand, expected in (((1,2,3,5), 1),
                               ((1,2,4,5), 1),
                               ((1,2,5,6), 1),
                               ((1,2,4,9), 1)):
            # bit is zero because current target 3 is absent, except
            # first example, which contains 3.
            target = 3
            actual = opening(hand, target, (row,), 2, Random(0))
            bit = int(target in hand)
            self.assertEqual(receiver_decode(actual, target), bit)
        for hand in ((1,3,5,6), (2,4,5,6), (3,3,9,10)):
            actual = opening(hand, 3, (row,), 2, Random(0))
            self.assertGreaterEqual(actual, 3)
            self.assertIsNone(receiver_decode(actual, 3))

    def test_private_actions_and_exact_original_deck_replay(self):
        # True physical original six-hand deals, not synthetic arbitrary cuts.
        for seed in range(1749600010, 1749600016):
            hands = deal(6, Random(seed))
            self.assertEqual(tuple(map(len, hands)), (5,)*6)
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({v:3 for v in range(1,11)}))
            won, history = play(hands, H248CoherentSix(),
                                Random(seed+10_000_000),
                                trace=True, cards_per_turn=1)
            self.assertEqual(bool(independent_replay(hands,history)>10), bool(won))
            self.assertTrue(all(tuple(seat for seat,_ in moves)==tuple(range(6))
                                for _before,moves,_after in history))
            audit(hands,history)

    def test_control_first_round_is_identical(self):
        for seed in range(1749600060,1749600067):
            hands=deal(6,Random(seed))
            histories=[]
            for policy in (champion_standard(6), H248CoherentSix()):
                _,trace=play(hands,policy,Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
                histories.append(trace)
            self.assertEqual(histories[0][:1],histories[1][:1])

    def test_exact_p_and_seed_registration(self):
        self.assertEqual(len(STARTS),2)
        self.assertEqual(paired_exact_p(0,0),1.0)
        self.assertEqual(paired_exact_p(4,4),1.0)
        self.assertEqual(paired_exact_p(10,0),2/2**10)


if __name__=="__main__":
    unittest.main()
