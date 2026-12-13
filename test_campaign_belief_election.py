"""Skeptical checks: original physical occupancy, rule limits, independent replay.

These tests establish code legality and auditability, NOT strategic strength.
"""
import unittest
from collections import Counter
from itertools import combinations
from random import Random
from game import deal,play
from campaign_belief_election import BeliefElection
from campaign_belief_election_development import audit,cohort,STARTS

class BeliefElectionChecks(unittest.TestCase):
    def test_initial_three_rank_one_cards_explicit_original_slots(self):
        # No model prior from another policy: enumerate 30 original slots.
        for n in (4,5,6):
            caps=(8,8,7,7) if n==4 else (30//n,)*n
            slots=tuple(s for s,k in enumerate(caps) for _ in range(k))
            chart=BeliefElection(n,phase=0,span=4)
            # Fix a seat with no rank1; the remaining three rank1 physical
            # positions are sampled exactly over the other 30-cap positions.
            seat=0
            others=[s for s in range(n) if s!=seat]
            remaining_slots=tuple(x for x in slots if x!=seat)
            expected=[0,0,0]
            for places in combinations(range(len(remaining_slots)),3):
                owned=Counter(remaining_slots[j] for j in places)
                nominated=set(chart.nominees(0,1))
                claims=sum((owned[s]>=1 and s in nominated)
                           or owned[s]>=2 for s in others)
                expected[min(claims,2)]+=1
            z=sum(expected)
            actual=chart.probability_other_claims(
                1,Counter(),Counter(),seat,0)
            for k in range(3):
                self.assertAlmostEqual(actual[k],expected[k]/z,places=12)

    def test_decentralized_callable_and_determinism(self):
        for n in (4,5,6):
            p=BeliefElection(n,phase=0,span=4,threshold=0.3)
            for i in range(20):
                hands=deal(n,Random(8000+n*100+i))
                for s,hand in enumerate(hands):
                    a=p(tuple(hand),1,(),s,Random(4))
                    b=p(tuple(hand),1,(),s,Random(700))
                    self.assertEqual(a,b)
                    self.assertIn(a,hand)

    def test_original_full_game_and_seven_round_four(self):
        for n in (4,5,6):
            p=BeliefElection(n,phase=0,span=4,threshold=0.0)
            for k in range(40):
                physical=deal(n,Random(100000+n*1000+k))
                won,hist=play(physical,p,Random(1000000+k),
                              trace=True,cards_per_turn=1)
                audit(physical,hist,won,n)
                self.assertLessEqual(len(hist),
                                     7 if n==4 else 30//n)

    def test_reproduce_frozen_two_game_prefix(self):
        for n in (4,5,6):
            result=cohort(n,STARTS[n][0],games=2)
            self.assertEqual(result['games'],2)
            self.assertTrue(result['independent_source_replay'])
            self.assertFalse(result['exact_posterior_claim'])
            self.assertEqual(len(bytes.fromhex(
                result['flags_hex']['belief'])),2)

    def test_known_posterior_limitation(self):
        # Revealed rank counts and own private hand determine card occupancy,
        # NOT a correctly policy-conditioned posterior over fellow agents.
        # First-row marginal exactness must never be marketed as a later
        # transcript-conditioned team-action probability.
        p=BeliefElection(6)
        initial=p.probability_other_claims(1,Counter({1:1}),Counter(),0,0)
        self.assertAlmostEqual(sum(initial),1)
        self.assertIn('approximation',
                      BeliefElection.__module__ and
                      __import__('campaign_belief_election').__doc__)

if __name__=='__main__':
    unittest.main()
