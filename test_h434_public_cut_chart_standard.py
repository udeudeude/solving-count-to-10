"""H434 legal private public temporal-cut controls and falsification tests."""
import unittest
from random import Random
from game import deal, play
from h434_public_cut_chart_standard import H434CutChart,public_cut,local_cut_action


class H434Tests(unittest.TestCase):
    def test_public_cut_capacity_and_determinism(self):
        for n in (5,6):
            for target in range(1,11):
                c=public_cut(target,n)
                self.assertTrue(target-1<=c<=10)
                self.assertTrue(c-target+1<=n)
                self.assertTrue(10-c<=n)
                self.assertEqual(c,public_cut(target,n))

    def test_known_pair_inversion_and_singleton_reserve(self):
        for mode in ('pair','reserve'):
            self.assertEqual(local_cut_action((7,9),7,8,9,mode),7)
            self.assertEqual(local_cut_action((7,9),7,8,7,mode),7)
            self.assertEqual(local_cut_action((7,7),7,8,7,mode),7)
            self.assertEqual(local_cut_action((7,9),7,6,9,mode),9)
        self.assertEqual(local_cut_action((1,9),7,8,9,'pair'),9)
        self.assertEqual(local_cut_action((1,9),7,8,9,'reserve'),1)
        self.assertEqual(local_cut_action((1,7),7,8,1,'reserve'),7)

    def test_original_prefix_identical_and_forced_final(self):
        for n in (5,6):
            for seed in range(3):
                h=deal(n,Random(20406470000+seed+n))
                for mode in ('pair','reserve'):
                    ref=lambda hand,t,hist,s,rng:min(hand)
                    old, a=play(h,ref,Random(1),trace=True,cards_per_turn=1)
                    new, b=play(h,H434CutChart(n,mode,ref),Random(1),trace=True,cards_per_turn=1)
                    self.assertEqual(a[:(4 if n==5 else 3)],b[:(4 if n==5 else 3)])
                    self.assertTrue(old or len(a)==(6 if n==5 else 5))
                    self.assertTrue(new or len(b)==(6 if n==5 else 5))

    def test_no_opponent_private_hand_call(self):
        for n in (5,6):
            p=H434CutChart(n,'pair',lambda hand,t,hist,seat,rng:hand[-1])
            prefix=tuple((1,tuple((s,1 if s==0 else 3) for s in range(n)),1)
                         for _ in range(4 if n==5 else 3))
            self.assertEqual(p((7,9),7,prefix,0,Random(0)),7)


if __name__=='__main__':unittest.main()
