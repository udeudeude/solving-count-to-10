"""Skeptical checks for penultimate no-regret public singleton shield."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import (
    LastCopyShield, champion, PENULTIMATE_ROUND, paired,
)


def fixed(v):
    return lambda hand, target, history, seat, rng: v


class TestLastCopyShield(unittest.TestCase):
    def test_exact_frontier_capacity_threshold(self):
        for n in (4,5,6):
            rnd = PENULTIMATE_ROUND[n]
            for t in range(1,12-n):
                v = t+n
                # Two copies of v already publicly used. v is now the
                # irreplaceable third copy and is TOO FAR to count this turn.
                hist = tuple((t,((0,v),(1,v)),t) if r==0
                             else (t,(),t) for r in range(rnd))
                policy = LastCopyShield(n, fixed(v))
                self.assertEqual(policy((v,1),t,hist,0,Random(0)),1)
                # One spent v does not establish last-copy status.
                one = ((t,((0,v),),t),)+hist[1:]
                self.assertEqual(policy((v,1),t,one,0,Random(0)),v)
                # A merely distant future card is not a certified last copy.
                self.assertEqual(policy((v,1),t,hist[:-1],0,Random(0)),v)
                self.assertEqual(policy((v,v),t,hist,0,Random(0)),v)
            # v = t+A-1 can be counted in one simultaneous A-seat round.
            t=1
            v=t+n-1
            hist=((t,((0,v),(1,v)),t),)+tuple((t,(),t) for _ in range(rnd-1))
            self.assertEqual(LastCopyShield(n,fixed(v))((v,1),t,hist,0,Random(0)),v)

    def test_source_engine_nonregression_and_frozen_opening(self):
        for n,count in ((4,120),(5,14),(6,6)):
            base=champion(n)
            shield=LastCopyShield(n,base)
            for k in range(count):
                seed=371000000+n*10000+k
                hands=deal(n,Random(seed))
                old,bt=play(hands,base,Random(seed+10_000_000),trace=True,cards_per_turn=1)
                new,ct=play(hands,shield,Random(seed+10_000_000),trace=True,cards_per_turn=1)
                self.assertFalse(old and not new,(n,seed))
                self.assertEqual(bt[:PENULTIMATE_ROUND[n]],ct[:PENULTIMATE_ROUND[n]])
                self.assertEqual(independent_replay(hands,bt)>10,old)
                self.assertEqual(independent_replay(hands,ct)>10,new)
                if bt!=ct:
                    before,moves,_=bt[PENULTIMATE_ROUND[n]]
                    other=dict(ct[PENULTIMATE_ROUND[n]][1])
                    shown=Counter(v for _,moves,_ in bt[:PENULTIMATE_ROUND[n]]
                                  for _,v in moves)
                    for seat,v in moves:
                        if other[seat]!=v:
                            self.assertEqual(shown[v],2)
                            self.assertGreaterEqual(v,before+n)
                    # Only one final round after the guarded choice;
                    # every surviving hand therein has exactly one card.
                    self.assertLessEqual(len(bt),PENULTIMATE_ROUND[n]+2)
                    self.assertLessEqual(len(ct),PENULTIMATE_ROUND[n]+2)

    def test_paired_interval(self):
        a=bytearray((0,1,1,0,1,0))
        b=bytearray((0,1,0,0,0,0))
        r,l,d,h=paired(a,b)
        self.assertEqual((r,l), (2,0))
        self.assertGreater(d,0)
        self.assertGreater(h,0)


if __name__=="__main__":
    unittest.main()
