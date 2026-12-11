"""H519 independently skeptical physical cards, probability and rank mutex."""
import unittest
from collections import Counter
from math import comb
from random import Random
from game import deal,play
from h519_tri_rank_safe_filler import (
    BLOCKS,MODES,ROLE,private_move,choose_opening,independent_physical,
    trial,fallback_probability,paired_p)

class H519Tests(unittest.TestCase):
    def test_three_rank_roles_are_public_disjoint(self):
        for n in (4,5,6):
            groups=ROLE[n]
            seats=tuple(s for g in groups for s in g)
            self.assertEqual(len(seats),n)
            self.assertEqual(sorted(seats),list(range(n)))
            self.assertTrue(all(len(group)<=2 for group in groups))

    def test_physical_mutex_exact_independently(self):
        # If a player holds two copies of a rank, no other player can
        # possess two copies in the original exactly-three-copy deck.
        for n in (4,5,6):
            for seed in range(20410090000+n*10,20410090025+n*10):
                hands=deal(n,Random(seed))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({r:3 for r in range(1,11)}))
                for r in range(4,11):
                    self.assertLessEqual(sum(h.count(r)>=2 for h in hands),1)
                for m in MODES:
                    moves,forced,heavy=choose_opening(hands,n,seed,m)
                    self.assertEqual(tuple(s for s,_ in moves),tuple(range(n)))
                    self.assertTrue(all(v in hands[s] for s,v in moves))
                    sc,t,death=independent_physical(hands,moves)
                    self.assertEqual(sc["public_necessary_rank_death"],int(bool(death)))
                    self.assertGreaterEqual(t,1)
                    if m=="tri_heavy":
                        self.assertGreaterEqual(heavy,0)
                        self.assertGreaterEqual(forced,0)

    def test_exact_fallback_probability_by_disjoint_hand_events(self):
        for n in (4,5,6):
            sizes=(8,8,7,7) if n==4 else (30//n,)*n
            expectation=sum(comb(9,k)/comb(30,k) for k in sizes)
            self.assertAlmostEqual(fallback_probability(n),expectation)
            self.assertLess(fallback_probability(n),.006)
        with self.assertRaises(ValueError):
            private_move((4,5),0,3,"tri_heavy")

    def test_paired_and_engine_replay_and_frozen_source(self):
        self.assertEqual(paired_p(0,0),1.)
        self.assertEqual(paired_p(0,10),1/512)
        for n in (4,5,6):
            seed=BLOCKS[n][0]
            hands=deal(n,Random(seed))
            for m in MODES:
                moves,_,_=choose_opening(hands,n,seed,m)
                def policy(hand,target,history,seat,rng):
                    return dict(moves)[seat] if not history else min(hand)
                won,hist=play(hands,policy,Random(seed+10000),
                              cards_per_turn=1,trace=True)
                self.assertEqual(hist[0][1],moves)
                self.assertEqual(hist[0][2],
                                 independent_physical(hands,moves)[1])
                self.assertTrue(won or len(hist)==(7 if n==4 else 30//n))
            out=trial(n,seed,2)
            self.assertEqual(out["games"],2)
            for mode in MODES:
                for k,hx in out["flags_hex"][mode].items():
                    self.assertEqual(sum(bytes.fromhex(hx)),out["metrics"][mode][k])
            with self.assertRaises(ValueError):
                trial(n,seed+1,2)

if __name__=="__main__":
    unittest.main()
