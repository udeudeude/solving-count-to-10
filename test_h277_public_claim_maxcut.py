"""H277 independent exhaustiveness checks and exact geometry against physical placements."""
import unittest
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random
from h277_public_claim_maxcut import (slot_worlds,local_score,graph_cut_score,
                                      optimize,second_difference)


def independent_play_count(worlds,owners,lam):
    """Pointwise independent physical action emulator, not cut algebra."""
    owner_set=set(owners)
    score=Fraction(0)
    for (a,b),mass in worlds.items():
        # Both target copies in same player's hand: its private numerical
        # monopoly proves no other target holder exists.
        actions=1 if a==b else int(a in owner_set)+int(b in owner_set)
        payoff=int(actions==1)-Fraction(lam)*int(actions==2)
        score+=mass*payoff
    return score


class H277Skeptics(unittest.TestCase):
    def test_every_subset_matches_independent_physical_claims_and_cut(self):
        caps_list=((3,3,2,2),(3,)*5,(3,)*6)
        for caps in caps_list:
            worlds=slot_worlds(caps)
            n=len(caps)
            self.assertEqual(sum(worlds.values()),comb(sum(caps),2))
            for mask in range(1<<n):
                owners=tuple(i for i in range(n) if mask>>i&1)
                for lam in (0,Fraction(1,2),1,2,3):
                    physical=independent_play_count(worlds,owners,lam)
                    self.assertEqual(physical,local_score(worlds,owners,lam))
                    self.assertEqual(physical,graph_cut_score(worlds,owners,lam))

    def test_quadratic_submodularity_for_all_claimant_sets(self):
        for caps in ((3,3,2,2),(3,)*5,(3,)*6):
            worlds=slot_worlds(caps)
            n=len(caps)
            for mask in range(1<<n):
                own={i for i in range(n) if mask>>i&1}
                for a,b in combinations(set(range(n))-own,2):
                    self.assertEqual(
                        second_difference(worlds,own,a,b,Fraction(3,2)),
                        -(2+Fraction(3,2))*worlds[(min(a,b),max(a,b))])

    def test_exact_optimal_policy_changes_with_collision_penalty(self):
        cases=[
            ((3,3,2,2),0,2,Fraction(33)),
            ((3,3,2,2),Fraction(7,10),2,Fraction(146,5)/5),
            ((3,3,2,2),1,1,Fraction(29)),
            ((3,)*5,0,2,Fraction(69)),
            ((3,)*5,1,2,Fraction(60)),
            ((3,)*5,3,1,Fraction(51)),
            ((3,)*6,0,3,Fraction(99)),
            ((3,)*6,1,2,Fraction(81)),
            ((3,)*6,4,1,Fraction(63)),
        ]
        for capacities,lam,size,score in cases:
            result=optimize(slot_worlds(capacities),len(capacities),lam)
            self.assertEqual(len(result["owners"]),size)
            self.assertEqual(result["score"],score)

    def test_independent_random_posterior_not_independent_seat_occupancy(self):
        rng=Random(277006)
        for n in (4,5,6):
            for _ in range(50):
                # Random joint posterior edge weights; no independence assumed.
                worlds={(i,j):rng.randrange(12)
                        for i in range(n) for j in range(i,n)}
                for mask in range(1<<n):
                    owners={i for i in range(n) if mask>>i&1}
                    self.assertEqual(local_score(worlds,owners,Fraction(2,3)),
                                     independent_play_count(worlds,owners,Fraction(2,3)))
                result=optimize(worlds,n,Fraction(2,3))
                self.assertEqual(result["score"],max(
                    independent_play_count(worlds,{i for i in range(n) if mask>>i&1},Fraction(2,3))
                    for mask in range(1<<n)))

if __name__=="__main__":
    unittest.main()
