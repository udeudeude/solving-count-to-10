"""Exhaustive own-hand structural null and independent legal full-game sanity."""
import unittest
from itertools import combinations_with_replacement
from random import Random
from game import deal,play
from h373_private_safe_filler_standard import CUT
from h376_public_attribution_terminal import terminal_choice_h376
from h378_private_mode_mix_standard import local_chart,H378Strategy

class H380ExactNull(unittest.TestCase):
    def test_every_one_or_two_card_private_hand_and_target(self):
        # All 10 singletons and all 55 multiset two-card hands, 4/5/6 seats,
        # targets1..10; fake history not needed for pointwise fallback theorem.
        hands=[(x,) for x in range(1,11)]
        hands.extend(combinations_with_replacement(range(1,11),2))
        for n in (4,5,6):
            for seat in range(n):
                for target in range(1,11):
                    for hand in hands:
                        chart=local_chart(n,"duplicate_future_favor",
                                          hand,target,(),seat)
                        if chart=="favor_seen":
                            self.assertEqual(len(hand),2)
                            self.assertEqual(hand[0],hand[1])
                            self.assertGreater(hand[0],target)
                        own=terminal_choice_h376(n,hand,target,(),seat,chart)
                        ordinary=terminal_choice_h376(
                            n,hand,target,(),seat,"avoid_seen")
                        self.assertEqual(own,ordinary,
                                         (n,seat,target,hand,chart))

    def test_real_original_deals_full_trace_identical(self):
        for n in (4,5,6):
            for i in range(15):
                hands=deal(n,Random(20378000000+n*1000+i))
                x,hx=play(hands,H378Strategy(n,"avoid_seen"),trace=True,
                          cards_per_turn=1)
                y,hy=play(hands,H378Strategy(n,"duplicate_future_favor"),
                          trace=True,cards_per_turn=1)
                self.assertEqual((x,hx),(y,hy))
                if len(hx)>=CUT[n]:
                    self.assertEqual(len(hands[0])-CUT[n],2)
                self.assertEqual(len(hx),len(hy))

if __name__=="__main__":
    unittest.main()
