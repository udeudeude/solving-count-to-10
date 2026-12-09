"""Independent adversarial checks for H345 original-physical opening theorem."""
import unittest
from itertools import combinations,product
from math import comb

from h345_first_rank_occupancy_optimum import (
    CAPS,DENOM,evaluate,exact_optimum,occupancy_profiles,
    physical_slot_profiles,optimal_doubles,
)


class H345FirstRankSkepticalTests(unittest.TestCase):
    def test_all_original_physical_placements_match_combinatorics(self):
        for capacities in CAPS.values():
            a=dict(occupancy_profiles(capacities))
            b=physical_slot_profiles(capacities)
            self.assertEqual(a,b)
            self.assertEqual(sum(b.values()),4060)
            self.assertTrue(all(sum(h)==3 for h in b))
            self.assertEqual(sum(x for x in b.values()),comb(30,3))

    def test_analytic_best_matches_exhaustive_full_tables(self):
        for n,winning in ((4,3108),(5,2836),(6,2560)):
            r=exact_optimum(n)
            self.assertEqual(r["best_count_per_4060"],winning)
            self.assertLess(r["safe_nominee_plus_monopoly"],winning)
            self.assertEqual(
                r["candidate_collisions"]+r["candidate_zero_claims"]+winning,
                DENOM)

    def test_unique_nominee_no_doomed_first_turn_from_three_target_plays(self):
        for caps in CAPS.values():
            n=len(caps)
            a=(1,)+(0,)*(n-1)
            b=(1,)*n
            for profile,_weight in occupancy_profiles(caps):
                plays=sum(int(q==3 or q==2 or (q==1 and a[i]))
                          for i,q in enumerate(profile))
                self.assertLessEqual(plays,2)

    def test_first_round_multiple_target_collision_exposes_tradeoff(self):
        for caps in CAPS.values():
            n=len(caps)
            unique=(1,)+(0,)*(n-1)
            majority=(1,)*n
            _ok,collision,_zero=evaluate(caps,unique,majority)
            self.assertGreater(collision,0)
            safe_a=(1,)+(0,)*(n-1)
            safe_result=evaluate(caps,safe_a,safe_a)
            self.assertEqual(safe_result[1],0)
            self.assertEqual(safe_result[0],{4:2646,5:2116,6:1810}[n])
            self.assertEqual(optimal_doubles(caps,unique),majority)

    def test_six_two_nominees_share_score_but_collide_more(self):
        n=6
        caps=CAPS[n]
        one=(1,0,0,0,0,0)
        two=(1,1,0,0,0,0)
        q1=evaluate(caps,one,(1,)*n)
        q2=evaluate(caps,two,(1,)*n)
        self.assertEqual(q1[0],2560)
        self.assertEqual(q2[0],2560)
        self.assertGreater(q2[1],q1[1])


if __name__=="__main__":
    unittest.main()
