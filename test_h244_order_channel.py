"""Independent H244 codebook, deadline and original STANDARD skeptic checks."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h243_zero_error_codebook import best_codebook
from h244_order_channel import (
    SIZES, STARTS, advance, encode_pair, decode_pair, monopoly_certificate,
    swap_slots, verify_simultaneous_swaps, max_disjoint, inspect, cohort,
)


class OrderChannelTests(unittest.TestCase):
    def test_triangle_one_round_impossible_two_round_universally_possible(self):
        family=((2,4),(4,6),(2,6))
        self.assertFalse(best_codebook(family)["all_supported"])
        for pair in family:
            for bit in (0,1):
                order=encode_pair(pair,bit)
                self.assertEqual(decode_pair(*order,7),bit)
                self.assertEqual(Counter(order),Counter(pair))
        # Test ALL 2-subsets of every valid obsolete alphabet.
        total=0
        for target in range(3,11):
            for pair in combinations(range(1,target),2):
                for bit in (0,1):
                    order=encode_pair(pair,bit)
                    self.assertEqual(decode_pair(*order,target),bit)
                    self.assertEqual(sorted(order),list(pair))
                    total+=1
        self.assertEqual(total,2*sum((t-1)*(t-2)//2 for t in range(3,11)))

    def test_erasure_and_invalid_pair(self):
        for first,second,target in ((2,2,8),(8,3,8),(3,8,8),(0,4,8)):
            self.assertIsNone(decode_pair(first,second,target))
        for pair,bit in (((2,2),0),((3,4),2),((0,3),1)):
            with self.assertRaises(ValueError):
                encode_pair(pair,bit)

    def test_independent_multisender_two_round_counting(self):
        # Three different owners emit three bits simultaneously, plus two
        # useful ranks are counted in other seats. Exhaust all 2^3 messages.
        history=((8,((0,2),(1,4),(2,6),(3,8)),9),
                 (9,((0,3),(1,5),(2,7),(3,9)),10))
        slots=swap_slots(history,0)
        self.assertEqual(slots,((0,2,3),(1,4,5),(2,6,7)))
        self.assertEqual(verify_simultaneous_swaps(history,0,slots),8)

    def test_public_reaction_is_not_globally_safe(self):
        # Target and all resources are locally invariant if receivers freeze
        # their actions. A receiver following a different public action can
        # spoil that invariance; H244 must not claim full-policy safety.
        first_low=advance(8,(2,4))
        first_high=advance(8,(3,4))
        self.assertEqual(first_low,first_high)
        self.assertEqual(advance(first_low,(3,8)),9)
        self.assertEqual(advance(first_high,(2,9)),8)

    def test_no_possible_two_round_obsolete_code_before_six_third_last(self):
        # SIX max hand length five: third-last round is index 2. To decode
        # before it, the first of two successive plays must be at index 0,
        # where the initial target is 1 and NOTHING is obsolete.
        self.assertEqual(max(SIZES[6]),5)
        self.assertEqual(max(SIZES[6])-3,2)
        self.assertEqual(tuple(v for v in range(1,11) if v<1),())
        self.assertEqual(max_disjoint((1,2,3)),(1,3))
        self.assertEqual(max_disjoint((0,1,2,3)),(0,2))

    def test_private_monopoly_certificate(self):
        self.assertTrue(monopoly_certificate((10,2,3),Counter({10:2}),8))
        self.assertFalse(monopoly_certificate((9,2,3),Counter({10:2}),8))

    def test_full_original_one_card_replay_and_observational_audit(self):
        for players in (4,5,6):
            for k in range(8):
                hands=deal(players,Random(2440000+players*100+k))
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                self.assertEqual(Counter(v for hand in hands for v in hand),
                                 Counter({v:3 for v in range(1,11)}))
                won,history=play(hands,champion_standard(players),
                                 Random(2441000+k),trace=True,cards_per_turn=1)
                counters,_=inspect(players,hands,history,won)
                self.assertEqual(counters["games"],1)
                self.assertEqual(counters["actual_wins"],int(won))
                self.assertLessEqual(counters["games_before_third_last"],
                                     counters["games_before_penultimate"])
                if players==6:
                    self.assertEqual(counters["slots_before_third_last"],0)

    def test_frozen_short_cohort_and_seed_rejection(self):
        for players in (4,5,6):
            out=cohort(players,STARTS[players][0],2)
            self.assertEqual(out["games"],2)
            self.assertEqual(out["counts"]["games"],2)
            with self.assertRaises(ValueError):
                cohort(players,STARTS[players][0]+5,2)


if __name__=="__main__":
    unittest.main()
