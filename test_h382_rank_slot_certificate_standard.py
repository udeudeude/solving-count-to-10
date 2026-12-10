"""Adversarial H382 proof checks and original-standard physical games."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal,play
from h134_prefix_ceiling_standard import advance
from h382_rank_slot_certificate_standard import (
    ROUNDS, CUT, H382SafeOverlay, champion_standard, compare, exact_p,
    fatal_last_copy, monopolized_necessary, saturated_forced, shield_decision)


def fake_public(players, rows, values):
    assert len(values)==players*rows
    return tuple((1,tuple(enumerate(values[i*players:(i+1)*players])),1)
                 for i in range(rows))


class H382SkepticalTests(unittest.TestCase):
    def test_exact_math_witness_two_distinct_irreplaceable_ranks(self):
        # A valid two-row residual shape for FIVE; 4 winning profiles out
        # of 32. Seat0 MUST play 7 before 8, independent of other hands.
        residual=((7,8),(9,2),(10,3),(1,4),(5,6))
        winners=[]
        for mask in product((0,1),repeat=5):
            first=[residual[s][mask[s]] for s in range(5)]
            after=advance(7,first)
            second=[residual[s][1-mask[s]] for s in range(5)]
            if advance(after,second)>10:
                winners.append((first,second))
        self.assertEqual(len(winners),4)
        self.assertEqual({first[0] for first,_ in winners},{7})
        self.assertEqual({second[0] for _,second in winners},{8})

    def test_saturation_not_limited_to_a_duplicate_only_hand(self):
        # The general theorem can apply at the FOUR penultimate row with
        # 3 cards, unlike H380's no-choice duplicate branch. This earlier
        # intervention is deliberately NOT enabled in H382's policy, since
        # it would require reconditioning H262's Bayesian final posterior.
        hist=fake_public(4,5,[7,7,8,8]+[
            1,1,2,2,3,3,4,4,5,5,6,6,9,9,10,10])
        self.assertEqual(monopolized_necessary((1,7,8),7,hist),(7,8))
        self.assertEqual(saturated_forced((1,7,8),7,hist,4),7)
        self.assertIsNone(fatal_last_copy((1,7,8),7,hist,1,4))

    def test_live_cut_and_card_legality(self):
        for n in (4,5,6):
            for mode in ("saturation","doom","both"):
                overlay=H382SafeOverlay(n,mode,champion_standard(n))
                # Two original-deck physical replays per count/mode.
                for seed in (4300+n,4400+n):
                    cards=deal(n,Random(seed))
                    won,h=play(cards,overlay,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                    self.assertLessEqual(len(h),ROUNDS[n])
                    self.assertTrue(won or len(h)==ROUNDS[n])
                    self.assertTrue(all(tuple(s for s,_ in moves)==
                                        tuple(range(n)) for _,moves,_ in h))

    def test_cut_only_no_posterior_leak(self):
        for n in (4,5,6):
            history=()
            hand=(1,2)
            choice,reason=shield_decision(hand,1,history,2,n,"both")
            self.assertEqual((choice,reason),(2,None))
            self.assertEqual(CUT[n],{4:6,5:4,6:3}[n])

    def test_doom_is_truly_last_copy_and_too_far(self):
        hist=fake_public(6,3,[10,10]+[
            1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8])
        self.assertEqual(fatal_last_copy((2,10),2,hist,10,6),
                         "unreachable_last_copy")
        self.assertIsNone(fatal_last_copy((2,10),2,hist,2,6))
        self.assertEqual(exact_p(0,0),1.)
        self.assertEqual(exact_p(2,0),.5)
        self.assertEqual(compare(bytes([1,0,1]),bytes([1,1,0]))["rescues"],1)

    def test_private_lower_rank_is_sound(self):
        hist=fake_public(5,4,[7,7,8,8]+[
            1,1,2,2,3,3,4,4,5,5,6,6,9,9,10,10])
        self.assertEqual(fatal_last_copy((7,8),7,hist,8,5),
                         "lower_private_monopoly")
        chosen,reason=shield_decision((7,8),7,hist,8,5,"both")
        self.assertEqual((chosen,reason),(7,"tight_private_rank_slots"))

if __name__=="__main__":
    unittest.main()
