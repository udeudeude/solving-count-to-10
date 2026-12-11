"""H470 skeptical independent checks: literal proof + original engine invariants."""
import unittest
from itertools import combinations
from random import Random
from collections import Counter

from game import deal
from h470_obsolete_order_channel import (
    advance, audit_two_round_swap, census, STARTS, LIMITS)


class ObsoleteOrderChannelTests(unittest.TestCase):
    def test_fully_exhaustive_two_other_card_singleton_rank_updates(self):
        # The rank test is exhaustive for one other playing rank in each row:
        # two sender permutations, targets 3..10, all possible 1..10 values.
        for t in range(3,11):
            for a,b in combinations(range(1,t),2):
                for x in range(1,11):
                    for y in range(1,11):
                        t1=advance(t,(a,x))
                        t1_alt=advance(t,(b,x))
                        self.assertEqual(t1,t1_alt)
                        self.assertEqual(advance(t1,(b,y)),
                                         advance(t1_alt,(a,y)))

    def test_original_decks_all_counts_with_adversarial_other_seats(self):
        counts=Counter()
        for n in (4,5,6):
            for seed in range(300):
                hands=deal(n,Random(n*100000+seed))
                self.assertEqual(tuple(map(len,hands)),
                                 (8,8,7,7) if n==4 else (30//n,)*n)
                for t in range(3,11):
                    for seat,h in enumerate(hands):
                        old=sorted(set(c for c in h if c<t))
                        if len(old)<2:continue
                        result=audit_two_round_swap(hands,t,seat,old[0],old[1])
                        self.assertEqual(len(result["targets"]),2)
                        counts[n]+=1
        self.assertTrue(all(counts[n]>100 for n in (4,5,6)))

    def test_small_original_champion_census_with_physical_replays(self):
        for n in (4,5,6):
            result=census(n,STARTS[n],2)
            self.assertEqual(result["games"],2)
            self.assertEqual(result["players"],n)
            self.assertTrue(result["champion_unmodified"])
            self.assertTrue(result["mathematical_conditional_swap_verified"])
            self.assertEqual(result["counts"]["games"],2)
            self.assertLessEqual(result["counts"].get("games_with_eligible_sender",0),2)

    def test_illegal_pseudo_signal_rejected(self):
        sample=deal(4,Random(66))
        # Cannot claim non-obsolete rank is invisible to current counting.
        with self.assertRaises(AssertionError):
            audit_two_round_swap(sample,2,0,2,4)


if __name__=="__main__":
    unittest.main()
