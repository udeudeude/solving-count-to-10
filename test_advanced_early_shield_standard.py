"""Skeptical one-card tests for early shields on advanced FIVE/SIX."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from final_round_reservation import independent_replay
from advanced_early_shield_standard import (
    AdvancedEarlyShield, fallback_choice, cohort
)
from last_copy_shield_standard import champion


class TestAdvancedEarlyShield(unittest.TestCase):
    def test_exact_capacity_guard_and_sharpness(self):
        for n in (5, 6):
            value = 1 + n
            fake_history = ((1,((0,value),(1,value)),1),)
            fixed = lambda hand,target,history,seat,rng: value
            wrapper = AdvancedEarlyShield(n,fixed,"safe")
            self.assertEqual(wrapper((value,1),1,fake_history,2,Random(0)),1)
            one = ((1,((0,value),),1),)
            self.assertEqual(wrapper((value,1),1,one,2,Random(0)),value)
            self.assertEqual(wrapper((value,value),1,fake_history,2,Random(0)),value)
            borderline = 1+n-1
            history2 = ((1,((0,borderline),(1,borderline)),1),)
            edge = AdvancedEarlyShield(n,
                lambda hand,target,history,seat,rng:borderline,"safe")
            self.assertEqual(edge((borderline,1),1,history2,2,Random(0)),
                             borderline)

    def test_incompatible_posterior_uses_legal_fallback(self):
        def impossible(hand,target,history,player,rng):
            raise AssertionError("no compatible physical posterior")
        for n in (5,6):
            p=AdvancedEarlyShield(n,impossible)
            self.assertEqual(p((3,8),2,(),0,Random(0)),3)
            self.assertEqual(p((1,3),4,(),0,Random(0)),1)
            self.assertEqual(fallback_choice((6,4),5,(),0,Random(0)),6)

    def test_source_engine_legal_and_first_divergence(self):
        for n, count in ((5,28),(6,8)):
            base=champion(n)
            shield=AdvancedEarlyShield(n,base,"safe")
            for k in range(count):
                seed=385000000+n*10000+k
                hands=deal(n,Random(seed))
                self.assertEqual([len(h) for h in hands],
                                 [30//n]*n)
                before,bh=play(hands,base,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
                after,sh=play(hands,shield,Random(seed+10_000_000),
                              trace=True,cards_per_turn=1)
                self.assertFalse(before and not after,(n,seed))
                self.assertEqual(independent_replay(hands,bh)>10,before)
                self.assertEqual(independent_replay(hands,sh)>10,after)
                if bh!=sh:
                    i=next(j for j,(a,b) in enumerate(zip(bh,sh)) if a!=b)
                    revealed=Counter(v for _,moves,_ in bh[:i]
                                     for _,v in moves)
                    self.assertEqual(bh[:i],sh[:i])
                    target,moves,_=bh[i]
                    next_moves=dict(sh[i][1])
                    self.assertTrue(any(
                        (revealed[v]==2 and v>=target+n)
                        for p,v in moves if v!=next_moves[p]))
                for t,moves,_ in sh:
                    self.assertEqual(len(moves),n)
                    self.assertEqual(len({p for p,v in moves}),n)


if __name__=="__main__":
    unittest.main()
