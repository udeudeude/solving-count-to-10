"""Independent mathematical and physical tests for H539 saturation."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h539_private_temporal_saturation import (
    STARTS,private_saturation,guard_pick,H539Saturation,trial)
from h537_cascade_window import independent_replay

class H539Tests(unittest.TestCase):
    def test_exact_pigeonhole_and_equal_hand_inertness(self):
        # Coherent 4-row FIVE public prefix: round1 counts through5,
        # subsequent rows stall at6; exactly two copies of 8 and 10 spent.
        hist=(
           (1,((0,1),(1,2),(2,3),(3,4),(4,5)),6),
           (6,((0,2),(1,8),(2,9),(3,10),(4,7)),6),
           (6,((0,3),(1,8),(2,9),(3,10),(4,7)),6),
           (6,((0,4),(1,5),(2,2),(3,3),(4,1)),6))
        own=(8,10)  # exactly two remaining seat0 cards
        S,R=private_saturation(own,6,hist,0,5)
        self.assertEqual((S,R),((8,10),2))
        for proposed in own:
            chosen,changed,_=guard_pick(own,6,hist,0,5,proposed)
            self.assertFalse(changed)
            self.assertEqual(chosen,proposed)
        # General bound: if each seat has exactly R cards and S has R
        # different ranks, any actual proposed card already belongs to S.
        self.assertEqual(set(own),set(S))
    def test_four_long_seat_extra_card_is_actionable(self):
        # At FOUR row7 the two long-hand seats have two cards left but
        # exactly one legal round remains. The spare must be left unplayed.
        rows=(
            (1,((0,1),(1,2),(2,3),(3,4)),5),
            (5,((0,5),(1,9),(2,6),(3,7)),8),
            (8,((0,6),(1,9),(2,4),(3,10)),8),
            (8,((0,3),(1,5),(2,1),(3,2)),8),
            (8,((0,4),(1,6),(2,7),(3,3)),8),
            (8,((0,5),(1,7),(2,10),(3,1)),8))
        # Rank9 publicly spent twice, surviving 9 privately owned.
        # Unlike FIVE/SIX, seat0 can retain its surplus 2 after row7.
        hand=(2,9)
        S,R=private_saturation(hand,8,rows,0,4)
        self.assertEqual((S,R),((9,),1))
        choice,changed,_=guard_pick(hand,8,rows,0,4,2)
        self.assertTrue(changed)
        self.assertEqual(choice,9)
    def test_publicly_obsolete_or_spent_is_excluded(self):
        n=6
        hist=((1,((0,1),(1,2),(2,3),(3,4),(4,5),(5,6)),3),)
        hand=(1,1,7,8)  # one publicly spent 1, two private 1s
        S,R=private_saturation(hand,3,hist,0,6)
        self.assertNotIn(1,S)
        self.assertEqual(R,4)
    def test_frozen_two_seed_real_game(self):
        for n in (4,5,6):
            out=trial(n,STARTS[n][0],2)
            self.assertEqual(out["regressions"],0)
            self.assertFalse(out["holdouts_used"])
            self.assertEqual(len(out["champion_flags_hex"]),4)
            self.assertEqual(len(out["challenger_flags_hex"]),4)
    def test_independent_physical_all_4_5_6(self):
        for n in (4,5,6):
            hands=deal(n,Random(90000+n))
            winner,history=play(hands,H539Saturation(n),Random(83000+n),
                                trace=True)
            self.assertEqual(independent_replay(hands,history,n)[0],winner)
    def test_invalid_hand_rejected(self):
        with self.assertRaises(ValueError):
            H539Saturation(3)
        with self.assertRaises(ValueError):
            private_saturation((1,),0,(),0,4)

if __name__=="__main__":
    unittest.main()
