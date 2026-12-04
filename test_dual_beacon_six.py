"""Skeptical tests for a second zero-error public 10 codeword in SIX."""
import unittest
from itertools import combinations
from random import Random

from beacon_yield_six import BeaconYieldSix
from dual_beacon_six import DualBeaconSix
from final_round_reservation import independent_replay
from game import deal,play
from rebalanced_six import RebalancedSix
from target_yield_six import control


class DualBeaconTests(unittest.TestCase):
    def test_second_codeword_is_not_an_ordinary_opening(self):
        deck=[v for v in range(1,11) for _ in range(3)]
        normal=RebalancedSix()
        candidate=DualBeaconSix()
        encoded=0
        for indices in combinations(range(30),5):
            hand=tuple(deck[i] for i in indices)
            old=normal(hand,1,(),4,Random(0))
            new=candidate(hand,1,(),4,Random(0))
            self.assertNotEqual(old,10)
            if new==10:
                encoded+=1
                self.assertEqual(old,2)
                self.assertEqual(hand.count(2),1)
                self.assertIn(10,hand)
            else:
                self.assertEqual(new,old)
        self.assertGreater(encoded,1000)

    def test_target_two_branch_provably_unique(self):
        policy=DualBeaconSix()
        qualifying=0
        for seed in range(198600000,198610000):
            hands=deal(6,Random(seed))
            won,hist=play(hands,policy,cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,hist)>10,won)
            if hist[0][1][4]!=(4,10) or hist[0][2]!=2:
                continue
            qualifying+=1
            self.assertGreaterEqual(len(hist),2)
            self.assertEqual(dict(hist[1][1])[4],2)
            self.assertEqual(sum(v==2 for _,v in hist[1][1]),1)
            self.assertGreaterEqual(hist[1][2],3)
        self.assertGreater(qualifying,2)

    def test_only_designated_first_round_seat_can_change(self):
        policy=DualBeaconSix()
        prior=BeaconYieldSix()
        for seed in range(199600000,199600180):
            hands=deal(6,Random(seed))
            _,candidate=play(hands,policy,cards_per_turn=1,trace=True)
            _,reference=play(hands,prior,cards_per_turn=1,trace=True)
            self.assertEqual(candidate[0][1][:4],reference[0][1][:4])
            self.assertEqual(candidate[0][1][5:],reference[0][1][5:])
            self.assertEqual(candidate[0][2]>=1,True)

    def test_primary_variant_rules_still_hold(self):
        for players in (4,5,6):
            policy=DualBeaconSix() if players==6 else control(players)
            for seed in range(199700000,199700065):
                hands=deal(players,Random(seed))
                won,hist=play(hands,policy,cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,hist)>10,won)
                if players==4:
                    self.assertEqual(sorted(map(len,hands)),[7,7,8,8])
                for r,(_,moves,_) in enumerate(hist):
                    self.assertEqual(tuple(p for p,_ in moves),
                                     tuple(i for i,h in enumerate(hands)
                                           if len(h)>r))


if __name__=="__main__":
    unittest.main()
