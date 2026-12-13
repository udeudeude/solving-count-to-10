"""Skeptical legal-input/one-card tests for offline-trained shared team actor."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from campaign_joint_actor_killer import (
    JointActor, INITIAL_WEIGHTS, pair, evaluate, train)


class JointActorTests(unittest.TestCase):
    def test_legal_original_four_five_six_replay(self):
        for n in (4,5,6):
            policy=JointActor(n)
            for seed in (20653990000,20653990001):
                hands=deal(n,Random(seed))
                won,hist=play(hands,policy,Random(seed+10000000),
                              cards_per_turn=1,trace=True)
                self.assertTrue(won or len(hist)==(7 if n==4 else 30//n))
                self.assertLessEqual(len(hist),7 if n==4 else 30//n)
                remaining=[Counter(h) for h in hands]
                target=1
                for before,moves,after in hist:
                    self.assertEqual(before,target)
                    self.assertEqual(tuple(p for p,v in moves),tuple(range(n)))
                    counts=Counter(v for p,v in moves)
                    for p,v in moves:
                        self.assertGreater(remaining[p][v],0)
                        remaining[p][v]-=1
                    while target<=10 and counts[target]==1:
                        target+=1
                    self.assertEqual(target,after)
                self.assertEqual(won,target>10)
                self.assertEqual(sum(sum(h.values()) for h in remaining),
                                 30-len(hist)*n)

    def test_deterministic_legal_private_decisions(self):
        for n in (4,5,6):
            actor=JointActor(n)
            a=actor((1,2,2,7),1,(),0,None)
            self.assertIn(a,(1,2,7))
            self.assertEqual(a,actor((7,2,1,2),1,(),0,None))
            self.assertIn(actor((9,),9,(),n-1,None),(9,))
            with self.assertRaises(ValueError): JointActor(n,(0,)*13)
            with self.assertRaises(ValueError): JointActor(n,INITIAL_WEIGHTS,n)

    def test_paired_independent_counts(self):
        t=pair((1,0,1,0,1),(0,1,1,0,0))
        self.assertEqual((t['rescues'],t['regressions']),(2,1))
        self.assertEqual(t['exact_two_sided_p'],1.0)

    def test_frozen_cohorts_not_training(self):
        for n in (4,5,6):
            actor=JointActor(n)
            with self.assertRaises(ValueError):
                evaluate(n,actor,20653000000+n*1000,2)


if __name__=='__main__':
    unittest.main()
