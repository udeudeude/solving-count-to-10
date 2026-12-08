"""Independent H250 mathematical, private-policy and original-deal skepticism."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h250_multicast_pulse import (multicast_action, reference_exact, inspect,
                                  cohort, STARTS)

class H250Tests(unittest.TestCase):
    def test_private_zero_false_positive_all_hands(self):
        n=0
        for size in (4,5,6,7):
            for hand in combinations_with_replacement(range(1,11),size):
                c=Counter(hand)
                if c[1]>2 or c[2]>2 or max(c.values())>3:
                    continue
                for t in (3,6,10):
                    for baseline in set(hand):
                        for mode in ("full","passive"):
                            a=multicast_action(hand,t,baseline,mode)
                            self.assertIn(a,hand)
                            self.assertFalse(a==1 and t not in hand)
                            if mode=="passive" and t in hand:
                                self.assertEqual(a,baseline)
                            if mode=="full" and 1 in hand and t in hand:
                                self.assertEqual(a,1)
                            n+=1
        self.assertGreater(n,100000)
    def test_sharp_suppression_cost(self):
        self.assertEqual(multicast_action((1,1,4,5),3,1,"full"),4)
        self.assertEqual(multicast_action((1,1,4,5),3,1,"passive"),4)
        self.assertEqual(multicast_action((1,2,3,8),3,3,"full"),1)
        self.assertEqual(multicast_action((1,2,3,8),3,3,"passive"),3)
        with self.assertRaises(ValueError):
            multicast_action((1,2,3,4),2,1,"full")
    def test_policy_blind_exact_geometry_all_counts(self):
        for players in (4,5,6):
            prev=0
            for k in (1,2,3):
                result=reference_exact(players,k)
                self.assertGreater(result["exact_worlds"],5000)
                self.assertGreater(result["any_rate"],result["fixed_rate"])
                self.assertGreater(result["any_rate"],prev)
                self.assertEqual(result["none"]+result["one"]+result["two"],
                                 result["exact_worlds"])
                prev=result["any_rate"]
    def test_original_one_card_replay(self):
        for players in (4,5,6):
            for j in range(4):
                seed=1756900000+players*100+j
                hands=deal(players,Random(seed))
                won,history=play(hands,champion_standard(players),
                                 Random(seed+10000000),trace=True,cards_per_turn=1)
                stats,_=inspect(players,hands,won,history)
                self.assertEqual(stats["games"],1)
                self.assertGreaterEqual(stats["full_any"],stats["passive_any"])
            with self.assertRaises(ValueError):
                cohort(players, STARTS[players][0]+1, 2)

if __name__ == "__main__":
    unittest.main()
