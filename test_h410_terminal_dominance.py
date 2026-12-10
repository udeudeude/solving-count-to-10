"""Independent H410 mathematical, physical, privacy and regression checks."""
import unittest
from collections import Counter
from random import Random
from unittest.mock import patch
from anonymous_terminal_standard import CUT
from game import deal,play,lowest
from h410_terminal_dominance import (
    H410Fence,certificate,residual,actual_harm,cohort,STARTS)

class H410Tests(unittest.TestCase):
    def test_primary_standard_physics(self):
        self.assertEqual((CUT[4],CUT[5],CUT[6]),(6,4,3))
        for players in (4,5,6):
            h=deal(players,Random(players))
            self.assertEqual(tuple(map(len,h)),{4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players])
            self.assertEqual(Counter(x for hand in h for x in hand),Counter({v:3 for v in range(1,11)}))
        with self.assertRaises(ValueError): H410Fence(3)
        with self.assertRaises(ValueError): H410Fence(5,"not_a_mode")
    def test_own_public_only(self):
        for players in (4,5,6):
            pfx=((1,(),1),)*CUT[players]
            ref=lambda hand,target,history,seat,rng: min(hand)
            arm=H410Fence(players,"dominance",ref)
            with patch("h410_terminal_dominance.certificate",
                       return_value=dict(other=9,dominates=True,zero=False)) as mock:
                self.assertEqual(arm((2,9),3,pfx,0,Random(0)),9)
                self.assertEqual(mock.call_args.args[:4],(players,(2,9),3,pfx))
                self.assertEqual(arm((2,9),3,pfx[:-1],0,Random(0)),2)
                self.assertEqual(arm((2,2),3,pfx,0,Random(0)),2)
            with patch("h410_terminal_dominance.certificate",
                       return_value=dict(other=9,dominates=True,zero=False)):
                self.assertEqual(H410Fence(players,"zero",ref)(
                    (2,9),3,pfx,0,Random(0)),2)
    def test_certificates_against_true_opponent_hands(self):
        for players in (4,5,6):
            for k in range(35):
                physical=deal(players,Random(20405610000+1000*players+k))
                won,history=play(physical,lowest,trace=True,cards_per_turn=1)
                if len(history)<=CUT[players]:continue
                pfx=history[:CUT[players]]
                target=pfx[-1][2]
                self.assertEqual(sum(residual(players,target,pfx)),
                                 {4:6,5:10,6:12}[players])
                left=[list(h) for h in physical]
                for _t,moves,_a in pfx:
                    for s,v in moves:left[s].remove(v)
                for s,hand in enumerate(left):
                    if len(set(hand))!=2:continue
                    c=certificate(players,hand,target,pfx,min(hand))
                    if c["zero"]:self.assertTrue(c["dominates"])
                    if c["dominates"]:
                        self.assertEqual(c["hurts"],0)
                        self.assertGreater(c["helps"],0)
                        self.assertFalse(actual_harm(
                            physical,pfx,s,min(hand),c["other"]))
    def test_four_no_fictional_eighth_round(self):
        original=deal(4,Random(9))
        win,history=play(original,lowest,trace=True,cards_per_turn=1)
        self.assertFalse(win)
        self.assertEqual((len(history),history[-1][2]),(7,10))
        left=[list(h) for h in original]
        for _t,moves,_a in history:
            for s,v in moves:left[s].remove(v)
        self.assertEqual(tuple(map(len,left)),(1,1,0,0))
    def test_very_small_fresh_end_to_end_originals(self):
        for players in (4,5,6):
            r=cohort(players,STARTS[players][0],games=2,audit=2)
            self.assertGreaterEqual(r["wins"]["zero"],r["wins"]["champion"])
            self.assertGreaterEqual(r["wins"]["dominance"],r["wins"]["champion"])

if __name__=="__main__":
    unittest.main()
