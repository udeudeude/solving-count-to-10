"""Independent skeptical checks for the SIX public-beacon protocol."""
import unittest
from itertools import combinations
from random import Random

from beacon_yield_six import BeaconYieldSix
from final_round_reservation import independent_replay
from game import deal, play
from rebalanced_six import RebalancedSix
from target_yield_six import control
from yield_opening_aware_six import YIELD_REBALANCED


class BeaconYieldTests(unittest.TestCase):
    def test_first_round_ten_is_a_perfect_certificate_exhaustive(self):
        # Every one of the C(30,5)=142506 physical five-card seat-0 hands.
        deck = [v for v in range(1,11) for _ in range(3)]
        normal = RebalancedSix()
        yielded = 0
        for indices in combinations(range(30), 5):
            hand = tuple(deck[i] for i in indices)
            old = normal(hand, 1, (), 0, Random(0))
            new = YIELD_REBALANCED(hand, 1, (), 0, Random(0))
            self.assertNotEqual(old, 10)
            if new == 10:
                yielded += 1
                self.assertEqual(old, 1)
                self.assertEqual(hand.count(1), 1)
                self.assertIn(10, hand)
            else:
                self.assertEqual(new, old)
        self.assertEqual(yielded, 20754)

    def test_beacon_guarantees_target_one_on_second_round(self):
        strategy = BeaconYieldSix()
        qualifying = 0
        for seed in range(189600000, 189601200):
            hands = deal(6, Random(seed))
            won, history = play(hands, strategy, trace=True,
                                cards_per_turn=1)
            self.assertEqual(independent_replay(hands,history)>10,won)
            if history[0][1][0] != (0,10) or history[0][2] != 1:
                continue
            qualifying += 1
            self.assertGreaterEqual(len(history), 2)
            self.assertEqual(dict(history[1][1])[0],1)
            self.assertEqual(
                sum(value==1 for _,value in history[1][1]),1)
            self.assertGreaterEqual(history[1][2],2)
        self.assertGreater(qualifying,40)

    def test_opening_unchanged_and_legal_one_card_all_primary_counts(self):
        strategy = BeaconYieldSix()
        for players in (4,5,6):
            policy = strategy if players == 6 else control(players)
            for seed in range(189700000,189700080):
                hands = deal(players,Random(seed))
                won,hist = play(hands,policy,cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,hist)>10,won)
                if players == 4:
                    self.assertEqual(sorted(map(len,hands)),[7,7,8,8])
                for r,(_,moves,_) in enumerate(hist):
                    expected = tuple(i for i,h in enumerate(hands)
                                     if len(h)>r)
                    self.assertEqual(tuple(p for p,_ in moves),expected)
                if players == 6:
                    _, ref=play(hands,YIELD_REBALANCED,trace=True,
                                cards_per_turn=1)
                    self.assertEqual(hist[0],ref[0])
                    if hist[0][1][0] != (0,10) or hist[0][2] != 1:
                        self.assertEqual(hist,ref)

    def test_independent_development_rescue_and_regression(self):
        # Seeds documented BEFORE repository-engine verification.
        candidate = BeaconYieldSix()
        for seed, original_wins, beacon_wins in (
                (183600030,False,True),
                (183600056,True,False)):
            hands = deal(6,Random(seed))
            old,old_hist = play(hands,YIELD_REBALANCED,trace=True)
            new,new_hist = play(hands,candidate,trace=True)
            self.assertEqual((old,new),(original_wins,beacon_wins))
            self.assertEqual(old_hist[0],new_hist[0])
            self.assertEqual(independent_replay(hands,old_hist)>10,old)
            self.assertEqual(independent_replay(hands,new_hist)>10,new)


if __name__=="__main__":
    unittest.main()
