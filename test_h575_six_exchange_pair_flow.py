"""Independent standard-game adversarial and exact combinatorial H575 skeptics."""
import unittest
from collections import Counter
from itertools import combinations, permutations
from fractions import Fraction
from math import factorial
from random import Random

from game import deal, play
from h575_six_exchange_pair_flow import (
    G,choices,matchings,cuts_for,allowed,construct,census,inverse_options)


def actual_original_game(hands,rows):
    assert len(rows)==6 and all(len(row)==5 for row in rows)
    before = tuple(Counter(hand) for hand in hands)
    assert all(len(hand)==6 for hand in hands)
    assert Counter(r for h in hands for r in h)==Counter({r:3 for r in range(1,11)})

    def hindsight_oracle(hand,target,history,seat,rng):
        # This AFTERGAME transcript is NOT a permissible private-hand policy.
        card = rows[len(history)][seat]
        assert card in hand
        return card

    won,history = play(hands,hindsight_oracle,Random(575),
                       trace=True,cards_per_turn=1)
    assert won and history[-1][2]==11 and len(history)<=6
    assert all(len(actions)==5 and len({r for _,r in actions})==5
               for _,actions,_ in history)
    assert tuple(Counter(h) for h in hands)==before


class H575SixSwapSkeptics(unittest.TestCase):
    def test_unchanged_four_five_six_standard_engine(self):
        for n,sizes in ((4,[8,8,7,7]),(5,[6]*5),(6,[5]*6)):
            hands=deal(n,Random(209911+n))
            self.assertEqual([len(h) for h in hands],sizes)
            self.assertEqual(Counter(r for h in hands for r in h),
                             Counter({r:3 for r in range(1,11)}))
            _,hist=play(hands,lambda h,target,history,seat,rng:min(h),
                        Random(1),trace=True,cards_per_turn=1)
            self.assertLessEqual(len(hist),{4:7,5:6,6:5}[n])
            self.assertTrue(all(len(row)==n for _,row,_ in hist))

    def test_independent_exhaustive_all_945_balanced_cut_certificate(self):
        parents=list(matchings())
        self.assertEqual(len(parents),945)
        hist=Counter()
        for parent in parents:
            feasible=set()
            for cut in combinations(range(1,10),5):
                boundaries=(0,)+cut+(10,)
                blocks=[set(range(boundaries[k]+1,boundaries[k+1]+1))
                        for k in range(6)]
                if all(not any(set(pair)<=block for pair in parent)
                       for block in blocks):
                    sizes=tuple(sorted(map(len,blocks)))
                    if sizes in ((1,1,2,2,2,2),(1,1,1,2,2,3)):
                        feasible.add(sizes)
            self.assertTrue(feasible)
            best=((1,1,2,2,2,2) if (1,1,2,2,2,2) in feasible
                  else (1,1,1,2,2,3))
            hist[best]+=1
            cuts=cuts_for(parent)
            sizes=tuple(sorted(b-a for a,b in zip((0,)+cuts,cuts+(10,))))
            self.assertEqual(sizes,best)
        self.assertEqual(hist,{(1,1,2,2,2,2):936,(1,1,1,2,2,3):9})

    def test_independently_recount_original_physical_deals(self):
        result=census()
        self.assertEqual(result['distinct_rank_hand_matrices'],2177280000)
        self.assertEqual(result['new_distinct_physical_deals'],514264826880000)
        self.assertEqual(result['total_certified_five_physical_deals'],569324114969400)
        self.assertEqual(Fraction(result['exact_certified_fraction']),
                         Fraction(569324114969400,factorial(30)//factorial(6)**5))
        counts=Counter()
        for graph in G:
            degree=Counter(s for edge in graph for s in edge)
            centers=[s for s in range(5) if degree[s]==3]
            self.assertEqual(sorted(degree.values()),[2,2,2,3,3])
            counts[tuple(sorted(centers)) in graph]+=1
        self.assertEqual(counts,{True:60,False:10})

    def test_all_20160_adversarial_parent_original_game_winners(self):
        parent=((1,2),(3,4),(5,6),(7,8),(9,10))
        cuts=cuts_for(parent)
        seen=set()
        inverse_counts=Counter()
        profiles=set()
        for graph in G:
            for ed in choices(graph,parent):
                cert=construct(parent,ed,cuts)
                self.assertIsNotNone(cert)
                hands,rows,assignments=cert
                identity=tuple(tuple(sorted(hand)) for hand in hands)
                self.assertNotIn(identity,seen)
                seen.add(identity)
                inverse_counts[len(inverse_options(hands))]+=1
                profiles.add(tuple(sorted(tuple(sorted(Counter(h).values()))
                                          for h in hands)))
                actual_original_game(hands,rows)
        self.assertEqual(len(seen),20160)
        self.assertEqual(inverse_counts,{1:18240,2:1920})
        self.assertEqual(len(profiles),1)

    def test_2500_fresh_parent_brute_force_independent_appointment_matching(self):
        rng=Random(2057512027)
        parents=list(matchings())
        for _ in range(2500):
            parent=rng.choice(parents)
            graph=rng.choice(G)
            edges=rng.choice(tuple(choices(graph,parent)))
            cuts=cuts_for(parent)
            allowed_rows,_=allowed(parent,edges,cuts)
            # Independent 720-permutation verifier, not the source bitmask solver.
            brute=next((perm for perm in permutations(range(6))
                        if all(perm[i] in allowed_rows[i] for i in range(6))),None)
            self.assertIsNotNone(brute)
            hands,rows,assignment=construct(parent,edges,cuts)
            self.assertEqual(set(assignment),set(range(6)))
            actual_original_game(hands,rows)

    def test_reject_illegal_card_source_and_duplicate_edge(self):
        parent=((1,2),(3,4),(5,6),(7,8),(9,10))
        edges=list(next(choices(G[0],parent)))
        u,v,x,y=edges[0]
        edges[0]=(u,v,10,y)
        with self.assertRaises(AssertionError):
            construct(parent,edges,cuts_for(parent))
        edges=list(next(choices(G[0],parent)))
        edges[1]=edges[0]
        with self.assertRaises(AssertionError):
            construct(parent,edges,cuts_for(parent))


if __name__=='__main__':
    unittest.main()
