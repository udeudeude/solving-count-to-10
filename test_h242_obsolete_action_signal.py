"""Skeptical construction and general legality, not champion efficacy tests."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h240_indistinguishable_original_worlds import physical_hands, SIZES
from h242_obsolete_action_signal import ObsoleteTimingBit, SIGNAL, CUT, prove

class H242Tests(unittest.TestCase):
    def test_six_hidden_world_pairs_all_lose_with_wrong_bit_and_win_with_signal(self):
        for n in (4,5,6):
            values=prove(n)
            self.assertTrue(values[('A',None)])
            self.assertTrue(values[('B',None)])
            self.assertFalse(values[('A',9)])
            self.assertFalse(values[('B',10)])
    def test_actor_full_private_hand_remains_indistinguishable(self):
        for n in (4,5,6):
            a=physical_hands(n,'A')
            b=physical_hands(n,'B')
            self.assertEqual(a[0],b[0])
            self.assertEqual(tuple(map(len,a)),SIZES[n])
            self.assertEqual(tuple(map(len,b)),SIZES[n])
            for hands in (a,b):
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({i:3 for i in range(1,11)}))
    def test_sentinel_signal_exactly_obsolete(self):
        for n,(_r,normal,transmit,next_card) in SIGNAL.items():
            self.assertLess(normal,9)
            self.assertLess(transmit,9)
            if next_card is not None:self.assertLess(next_card,9)
            self.assertLess(_r,CUT[n])
    def test_general_random_original_deal_is_legal_without_global_hands(self):
        for n in (4,5,6):
            for k in range(40):
                hands=deal(n,Random(242100000+n*1000+k))
                won,trace=play(hands,ObsoleteTimingBit(n),Random(k),
                               cards_per_turn=1,trace=True)
                self.assertEqual(won,independent_replay(hands,trace)>10)
                for r,(_t,moves,_a) in enumerate(trace):
                    self.assertEqual(tuple(s for s,_ in moves),
                      tuple(s for s,count in enumerate(SIZES[n]) if count>r))
if __name__=='__main__':unittest.main()
