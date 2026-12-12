"""Independent skeptical crosschecks for H554 and H555."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from game import deal as original_deal
from h543_four_rank_mask_trial import role_pick
from h550_public_action_information_atlas import seat_information
from h554_independent_rank4_zonotope import atlas, compositions, pick, stats, point
from h555_joint_mask_original import deal, pick as h553_pick, score, block, select, family, RISK


class H554H555Skeptic(unittest.TestCase):
    def test_every_rank_multiset_matches_physical_count(self):
        for size in (5,6,7,8):
            cs=compositions(size)
            self.assertTrue(all(len(x)==10 and sum(x)==size and max(x)<=3 for x in cs))
            self.assertEqual(sum(__import__('math').prod(comb(3,c) for c in x) for x in cs),
                             comb(30,size))

    def test_independent_prior_atlas_reproduced(self):
        for n,seat,mask in ((4,0,5),(4,2,11),(4,3,11),
                            (5,0,3),(5,4,31),(6,0,7),(6,5,15)):
            bit=int(bool(mask&(1<<seat)))
            new=stats(n,seat,bit)
            old=seat_information(n,seat,mask)['rank_information']['4']
            self.assertAlmostEqual(new[0],old['prob_retained'],places=11)
            self.assertAlmostEqual(new[1],old['mutual_information_bits'],places=11)
            self.assertAlmostEqual(new[2],old['conditional_entropy_bits'],places=11)

    def test_affine_all_masks_and_dominance_is_specific(self):
        data=atlas()
        self.assertEqual((data['4']['masks'],data['5']['masks'],data['6']['masks']),
                         (16,32,64))
        self.assertEqual(data['4']['risk_dominated_by'],[11])
        self.assertEqual(data['5']['risk_dominated_by'],[])
        self.assertEqual(data['6']['risk_dominated_by'],[])
        self.assertEqual((data['4']['distinct_coordinate_points'],
                          data['5']['distinct_coordinate_points'],
                          data['6']['distinct_coordinate_points']),(16,10,7))
        for n in (4,5,6):
            a=point(n,0)
            for mask in range(1<<n):
                for k in (0,1):
                    rhs=a[k]+sum((stats(n,s,1)[k]-stats(n,s,0)[k])/n
                                 for s in range(n) if mask>>s&1)
                    self.assertAlmostEqual(rhs,point(n,mask)[k],places=11)

    def test_independent_actual_physical_dealer_and_role_policy(self):
        for n in (4,5,6):
            for seed in (20412240001,20412250001,20412260001,20412241017):
                hands=deal(n,seed)
                self.assertEqual(hands,tuple(tuple(h) for h in original_deal(n,Random(seed))))
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({v:3 for v in range(1,11)}))
                for mask in (0,RISK[n],(1<<n)-1):
                    for seat,hand in enumerate(hands):
                        self.assertEqual(h553_pick(hand,seat,n,mask),
                                         role_pick(hand,seat,n,mask))
                    before=score(hands,n,mask)
                    self.assertEqual(len(before[3]),n)
                    self.assertTrue(1<=before[4]<=11)
                    self.assertEqual(before[1],int(before[4]>=5))

    def test_four_information_dominator_cannot_count_four(self):
        # Direct independent counterexamples plus the all-hands argument:
        # When 1,2,3 are singletons, seat 2 is the only seat left for 4.
        # Seat 2 has no 1-4 role; with seven cards and at most three 4s
        # it either plays >=5 or chooses a smaller 1-3, never a 4.
        for seed in range(20412241000,20412241000+400):
            self.assertEqual(score(deal(4,seed),4,11)[1],0)

    def test_equal_single_seat_information_not_equal_joint_progress(self):
        self.assertAlmostEqual(point(5,3)[0],point(5,12)[0],places=12)
        self.assertAlmostEqual(point(5,3)[1],point(5,12)[1],places=12)
        self.assertAlmostEqual(point(6,7)[0],point(6,56)[0],places=12)
        self.assertAlmostEqual(point(6,7)[1],point(6,56)[1],places=12)
        self.assertEqual(len(family(5)),6)
        self.assertEqual(len(family(6)),20)

    def test_small_original_trials_replay(self):
        for n in (4,5,6):
            row=block(n,{4:20412240000,5:20412250000,6:20412260000}[n],5)
            self.assertEqual(row['games'],5)
            for mask in family(n):
                expected=[score(deal(n,row['start']+j),n,mask) for j in range(5)]
                actual=row['metrics'][str(mask)]
                self.assertEqual(actual['through3'],sum(x[0] for x in expected))
                self.assertEqual(actual['through4'],sum(x[1] for x in expected))
                self.assertEqual(actual['fatal'],sum(x[2] for x in expected))
                self.assertEqual(row['flags'][mask],bytearray(x[1] for x in expected))
            self.assertIn(select(n,row['metrics']),family(n))


if __name__=='__main__':
    unittest.main()
