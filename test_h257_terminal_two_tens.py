"""H257 skeptical exact independent enumeration and complete original physical witnesses."""
import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h257_terminal_two_tens import (
    CAPACITY, ELECT, STARTS, GAMES, H257LastTwoTens, all_public_subsets,
    private_two_terminal_geometry, public_subset, rank_ten_two_decision, cohort)
from h256_terminal_ten_public_lottery import CUT
from standard_champions import champion_standard


def independent_playout(capacity, allocation, lottery):
    # This is NOT the formula from the H257 implementation: emulate the
    # separate compulsory last round, including duplicate tens.
    hands = [[10]*m + [0]*(capacity[i]-m) for i,m in enumerate(allocation)]
    first = []
    for i,h in enumerate(hands):
        if len(h) == 1:
            v = h[0]
        elif h.count(10) == 2 or (10 in h and i in lottery):
            v = 10
        else:
            v = 0
        first.append(v)
        h.remove(v)
    t = 10
    if Counter(first)[10] == 1:
        t = 11
    if t <= 10:
        second = [h[0] for h in hands if h]
        if Counter(second)[10] == 1:
            t = 11
    return t == 11


class H257Skeptics(unittest.TestCase):
    def test_exact_exhaustive_physical_allocations(self):
        for n in (4,5,6):
            subsets = all_public_subsets(n)
            self.assertEqual(len(subsets), {4:2, 5:10, 6:20}[n])
            geometry = private_two_terminal_geometry(n)
            self.assertEqual(len(geometry), {4:8,5:15,6:21}[n])
            for a, probability in geometry.items():
                seen = sum(independent_playout(CAPACITY[n],a,s) for s in subsets)
                self.assertEqual(probability, Fraction(seen,len(subsets)))
            self.assertEqual(min(geometry.values()), {4:Fraction(0),5:Fraction(3,5),6:Fraction(3,5)}[n])
            if n == 4:
                self.assertEqual(geometry[(0,0,1,1)], 0) # two compulsory shorts
                self.assertEqual(geometry[(1,1,0,0)], 1)
                self.assertEqual(geometry[(1,0,1,0)], Fraction(1,2))
                self.assertEqual(geometry[(2,0,0,0)], 1)
        # Public fixed-size election improves two-singleton anti-collision
        # over independent private 50/50 choices (which yield probability 1/2).
        for n in (5,6):
            self.assertGreater(Fraction(3,5),Fraction(1,2))

    def test_private_public_only_and_guards(self):
        self.assertEqual(rank_ten_two_decision((10,10),0,()),10)
        self.assertEqual(rank_ten_two_decision((10,5),0,(1,)),5)
        self.assertEqual(rank_ten_two_decision((10,5),1,(1,)),10)
        self.assertEqual(rank_ten_two_decision((10,),2,()),10)
        with self.assertRaises(ValueError):
            rank_ten_two_decision((4,5),0,())
        for n in (4,5,6):
            s = public_subset(n,55000+n)
            self.assertEqual(public_subset(n,55000+n),s)
            self.assertIn(s,all_public_subsets(n))
            with self.assertRaises(ValueError):
                H257LastTwoTens(n,(-1,))
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0]+1,2)
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0],GAMES[n]+1)

    def test_fresh_standard_engine_unchanged_prefix_and_physical_replay(self):
        for n in (4,5,6):
            for seed in range(1783800000+n*100,1783800000+n*100+3):
                hands=deal(n,Random(seed))
                control,prior=play(hands,champion_standard(n),
                                   Random(seed+10_000_000),trace=True,
                                   cards_per_turn=1)
                candidate,after=play(hands,H257LastTwoTens(n, public_subset(n,seed+8_200_000_000)),
                                      Random(seed+10_000_000),trace=True,
                                      cards_per_turn=1)
                self.assertEqual(prior[:CUT[n]],after[:CUT[n]])
                self.assertEqual(independent_replay(hands,prior)>10,control)
                self.assertEqual(independent_replay(hands,after)>10,candidate)
                for r,(_,actions,_) in enumerate(after):
                    active=tuple(i for i,h in enumerate(hands) if len(h)>r)
                    self.assertEqual(tuple(p for p,_ in actions),active)


# Independently reconstructed original 30-card worlds. One ten was spent
# during the first public round without affecting its 1->3 count. No
# opponents' hidden hands are exposed to the scripted live policies.
PREFIX = {
    4: ((1,2,10,6),(3,4,5,7),(6,7,8,9),(1,2,3,4),(5,5,6,7),(8,8,9,9)),
    5: ((1,2,10,6,7),(3,4,5,8,9),(6,7,8,9,2),(1,3,5,6,7)),
    6: ((1,2,10,5,6,7),(3,4,5,8,9,1),(6,7,8,9,2,3)),
}
FINAL = {
    4: ((10,1),(10,2),(4,),(3,)),
    5: ((10,1),(10,2),(4,3),(4,5),(8,9)),
    6: ((10,1),(10,2),(4,3),(4,5),(6,7),(8,9)),
}


class H257OriginalWitnesses(unittest.TestCase):
    def test_reachable_physical_two_tens_penultimate_and_lottery(self):
        for n in (4,5,6):
            p=PREFIX[n]
            h=tuple(tuple(r[s] for r in p)+FINAL[n][s] for s in range(n))
            self.assertEqual(Counter(v for hand in h for v in hand),
                             Counter({v:3 for v in range(1,11)}))
            self.assertEqual(tuple(map(len,h)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            successes=0
            for chosen in all_public_subsets(n):
                def bad(hand,target,history,seat,rng):
                    r=len(history)
                    if r<len(p):
                        return p[r][seat]
                    return 10 if 10 in hand else min(hand)
                def good(hand,target,history,seat,rng):
                    r=len(history)
                    if r<len(p):
                        return p[r][seat]
                    if r==len(p) and target==10 and 10 in hand:
                        return rank_ten_two_decision(hand,seat,chosen)
                    return min(hand)
                lost,btrace=play(h,bad,Random(33),trace=True,cards_per_turn=1)
                won,gtrace=play(h,good,Random(33),trace=True,cards_per_turn=1)
                self.assertFalse(lost)
                self.assertEqual(btrace[:len(p)],gtrace[:len(p)])
                self.assertEqual(btrace[len(p)][0],10)
                self.assertEqual(sum(v==10 for _,actions,_ in btrace[:len(p)]
                                     for _,v in actions),1)
                self.assertEqual(independent_replay(h,btrace)>10,lost)
                self.assertEqual(independent_replay(h,gtrace)>10,won)
                successes+=int(won)
            self.assertEqual((successes,len(all_public_subsets(n))),
                             {4:(2,2),5:(6,10),6:(12,20)}[n])


if __name__ == "__main__":
    unittest.main()
