"""Skeptical checks for exact 7/8/9/10 zero-error six-player beacons."""
import unittest
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

from beacon_yield_six import BeaconYieldSix
from final_round_reservation import independent_replay
from game import deal, play
from high_beacon_six import HighBeaconSix
from rebalanced_six import RebalancedSix
from target_yield_six import control

DECK = tuple(v for v in range(1,11) for _ in range(3))


class HighBeaconTests(unittest.TestCase):
    def test_exhaustive_natural_fallbacks_and_zero_error_triggers(self):
        base = RebalancedSix()
        variants = {s: HighBeaconSix(s) for s in (7,8,9,10)}
        natural = Counter()
        signalled = Counter()
        # All C(30,5) physical hands, without replacing equal card copies
        # with an incorrect uniform distribution of unique value patterns.
        total = 0
        for indices in combinations(range(30),5):
            hand = tuple(DECK[i] for i in indices)
            total += 1
            ordinary = base(hand,1,(),0,Random(0))
            for s, policy in variants.items():
                new = policy(hand,1,(),0,Random(0))
                if ordinary == s:
                    natural[s] += 1
                    self.assertNotEqual(new,s)
                    self.assertGreater(new,s)
                if new == s:
                    signalled[s] += 1
                    self.assertEqual(ordinary,1)
                    self.assertEqual(hand.count(1),1)
                    self.assertIn(s,hand)
                elif ordinary != s:
                    self.assertEqual(new,ordinary)
        self.assertEqual(total,comb(30,5))
        for s in (7,8,9,10):
            expected = comb(3*(11-s),5) - (
                comb(3*(10-s),5) if 3*(10-s)>=5 else 0)
            self.assertEqual(natural[s],expected)
            self.assertEqual(signalled[s],20754)
        self.assertEqual([natural[s] for s in (7,8,9,10)],
                         [666,120,6,0])

    def test_sacrificial_high_choices_have_identical_immediate_frontier(self):
        # Even without fixing other players' plays, 6 simultaneous cards
        # cannot complete seven distinct values. For all 10^5 possible
        # co-player action vectors, exchanging one high card (7..10)
        # for another never affects round-one advancement.
        def advance(chosen):
            c=Counter(chosen)
            t=1
            while c[t]==1:
                t+=1
            return t
        for other in product(range(1,11),repeat=5):
            target = advance((7,)+other)
            for s in (8,9,10):
                self.assertEqual(target,advance((s,)+other))

    def test_ten_variant_reproduces_existing_beacon_exactly(self):
        new, old = HighBeaconSix(10), BeaconYieldSix()
        for seed in range(207600000,207600200):
            hands=deal(6,Random(seed))
            self.assertEqual(play(hands,new,trace=True,cards_per_turn=1),
                             play(hands,old,trace=True,cards_per_turn=1))

    def test_guaranteed_public_lock_and_primary_rule_parity(self):
        for s in (7,8,9,10):
            certified=0
            for seed in range(208600000,208601500):
                hands=deal(6,Random(seed))
                won,history=play(hands,HighBeaconSix(s),
                                 cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,history)>10,won)
                if history[0][1][0]!=(0,s):
                    continue
                self.assertEqual(hands[0].count(1),1)
                certified+=1
                if history[0][2]==1:
                    self.assertEqual(dict(history[1][1])[0],1)
                    self.assertEqual(sum(v==1 for _,v in history[1][1]),1)
                    self.assertGreaterEqual(history[1][2],2)
            self.assertGreater(certified,140)

        for players in (4,5,6):
            policy=HighBeaconSix(9) if players==6 else control(players)
            for seed in range(209600000,209600030):
                hands=deal(players,Random(seed))
                won,history=play(hands,policy,cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,history)>10,won)
                if players==4:
                    self.assertEqual(sorted(map(len,hands)),[7,7,8,8])
                for r,(_,moves,_) in enumerate(history):
                    self.assertEqual(tuple(p for p,_ in moves),
                                     tuple(p for p,h in enumerate(hands)
                                           if len(h)>r))

    def test_reject_unreachable_and_fake_beacon(self):
        for value in (1,6,11):
            with self.assertRaises(ValueError):
                HighBeaconSix(value)
        # An opening 9 by another seat cannot be misread as a seat-0 beacon.
        policy=HighBeaconSix(9)
        hand=(1,2,3,4)
        history=((1,tuple((p,9 if p==2 else 8) for p in range(6)),1),)
        self.assertEqual(policy(hand,1,history,0,Random(0)),
                         RebalancedSix()(hand,1,history,0,Random(0)))


if __name__=="__main__":
    unittest.main()
