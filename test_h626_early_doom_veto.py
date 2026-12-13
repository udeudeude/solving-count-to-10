"""H626 independent finite-rule skeptics; also run test_standard_four_five_six."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random
from game import deal
from h382_rank_slot_certificate_standard import fatal_last_copy
from h626_early_doom_veto import CAP,BLOCKS,MODES,choose,fallback

class H626Skeptics(unittest.TestCase):
    def test_physical_deck_deal_and_disjoint_registered_seeds(self):
        self.assertEqual(CAP,{4:7,5:6,6:5})
        all_seeds=set()
        for n,starts in BLOCKS.items():
            for start in starts:
                seeds=set(range(start,start+150))
                self.assertFalse(all_seeds&seeds)
                all_seeds.update(seeds)
            for seed in range(5):
                hands=deal(n,Random(n*1000+seed))
                self.assertEqual(tuple(map(len,hands)),
                    (8,8,7,7) if n==4 else (30//n,)*n)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))

    def test_earliest_gap_veto(self):
        history=((1,((0,9),(1,9),(2,1),(3,4)),2),)
        hand=(9,1,5)
        self.assertEqual(fatal_last_copy(hand,2,history,9,4),
                         "unreachable_last_copy")
        for mode in MODES:
            self.assertEqual(choose(4,mode,hand,2,history,9),
                             (1,"unreachable_last_copy"))
        self.assertEqual(choose(4,"dual",hand,2,history*4,9),(9,None))

    def test_private_monopoly_only_and_obsolete_gate(self):
        history=((1,((0,1),(1,2),(2,6),(3,6)),3),
                 (3,((0,3),(1,3),(2,7),(3,8)),3))
        hand=(3,6,5)
        self.assertEqual(fatal_last_copy(hand,3,history,6,4),
                         "lower_private_monopoly")
        self.assertEqual(choose(4,"gap",hand,3,history,6),(6,None))
        self.assertEqual(choose(4,"obsolete",hand,3,history,6),(6,None))
        self.assertEqual(choose(4,"dual",hand,3,history,6),
                         (5,"lower_private_monopoly"))

    def test_boundary_not_doomed(self):
        history=((1,((0,1),(1,2),(2,6),(3,6)),3),)
        hand=(6,4,5)
        self.assertIsNone(fatal_last_copy(hand,3,history,6,4))
        for mode in MODES:
            self.assertEqual(choose(4,mode,hand,3,history,6),(6,None))
        self.assertEqual(fallback((10,3,1),5,()),3)

    def test_full_multiset_capacity_falsifier(self):
        for n in CAP:
            for target in range(1,11):
                for y in range(target+n,11):
                    for rest in combinations_with_replacement(
                            range(1,11),n-1):
                        counts=Counter((y,)+rest)
                        advanced=target
                        while advanced<=10 and counts[advanced]==1:
                            advanced+=1
                        self.assertLessEqual(advanced,y)

if __name__=="__main__":
    unittest.main()
