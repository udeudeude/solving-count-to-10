"""Independent skeptical H282 checks, including actual game.py one-card replay."""
import unittest
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

from h282_first_round_gap import (
    SIZES, first_round_12_possible, pair_count_profiles,
    no_communication_family, opening_impossibility,
    physical_pair_counterexample, physical_triple_counterexample_six
)


class H282Tests(unittest.TestCase):
    def test_all_4755_occupancy_profiles(self):
        expected={4:(400,1400),5:(1225,100),6:(3130,0)}
        for p,(profiles,bad) in expected.items():
            x=pair_count_profiles(p)
            self.assertEqual(x["distinct_rank_occupancy_profiles"],profiles)
            self.assertEqual(x["all_colored_slot_placements"],11875500)
            self.assertEqual(x["unfeasible_colored_slot_placements"],bad)

    def test_family_legal_and_holder_private_hand_indistinguishable(self):
        for p in (4,5,6):
            family=no_communication_family(p)
            self.assertEqual(len(family),comb(p,3))
            for seat in range(p):
                holder_hands=[tuple(sorted(h[seat])) for S,h in family if seat in S]
                self.assertEqual(len(set(holder_hands)),1)
            for S,hands in family:
                self.assertEqual(tuple(map(len,hands)),SIZES[p])
                self.assertEqual(len(S),3)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))

    def test_information_upper_bound_by_independent_enumeration(self):
        targets={4:(3,4,[1]),5:(6,10,[1,2]),6:(12,20,[2])}
        for p,(success,worlds,ks) in targets.items():
            obj=opening_impossibility(p)
            self.assertEqual(obj["exact_best_uniform_family_success"],(success,worlds))
            self.assertEqual(obj["optimal_number_of_fixed_first_round_claimants"],ks)
            for bits in product((0,1),repeat=p):
                count=sum(sum(bits[s] for s in S)==1
                          for S in combinations(range(p),3))
                self.assertLessEqual(count,success)
                self.assertLess(count,worlds)

    def test_real_deck_adversarial_witnesses(self):
        for p in (4,5):
            self.assertIsNone(first_round_12_possible(physical_pair_counterexample(p)))
        h=physical_triple_counterexample_six()
        x=first_round_12_possible(h)
        self.assertIsNotNone(x)
        self.assertEqual(Counter(x)[1],1)
        self.assertEqual(Counter(x)[2],1)

    def test_untouched_original_engine_replays_first_round(self):
        # OFFLINE omniscient first-turn assignment for a theorem, NOT a live strategy.
        from game import deal,play
        for p in (4,5,6):
            for i in range(40):
                h=deal(p,Random(2026282000+1000*p+i))
                first=first_round_12_possible(h)
                if p==6:self.assertIsNotNone(first)
                if first is None:continue
                def retrospective(own,target,history,seat,rng):
                    return first[seat] if not history else min(own)
                won,history=play(h,retrospective,Random(9),trace=True,cards_per_turn=1)
                moves=history[0][1]
                self.assertEqual(len(moves),p)
                self.assertEqual(Counter(v for _,v in moves)[1],1)
                self.assertEqual(Counter(v for _,v in moves)[2],1)
                self.assertGreaterEqual(history[0][2],3)


if __name__=="__main__":
    unittest.main()
