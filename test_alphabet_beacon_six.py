"""Independent skeptical checks for the noisy two-symbol SIX beacon."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from alphabet_beacon_six import AlphabetBeaconSix, cohort
from beacon_yield_six import BeaconYieldSix
from final_round_reservation import independent_replay
from game import deal, play
from high_beacon_six import REBALANCED
from target_yield_six import control


class AlphabetBeaconTests(unittest.TestCase):
    def test_exhaustive_exact_signal_masses_and_failure_support(self):
        deck = tuple(v for v in range(1, 11) for _ in range(3))
        for secondary in (8, 9):
            protocol = AlphabetBeaconSix(secondary)
            counts = Counter()
            for indices in combinations(range(30), 5):
                hand = tuple(deck[i] for i in indices)
                ordinary = REBALANCED(hand, 1, (), 0, Random(0))
                move = protocol(hand, 1, (), 0, Random(0))
                self.assertIn(move, hand)
                if move == 10:
                    counts["primary"] += 1
                    self.assertEqual(hand.count(1), 1)
                    self.assertEqual(ordinary, 1)
                elif move == secondary:
                    if hand.count(1) == 1 and ordinary == 1:
                        counts["secondary_true"] += 1
                        self.assertNotIn(10, hand)
                    else:
                        counts["secondary_false"] += 1
                        self.assertEqual(set(hand), {secondary, 10})
                if ordinary == secondary:
                    counts["ordinary_secondary"] += 1
                    if set(hand) != {secondary, 10}:
                        self.assertNotEqual(move, secondary)
                # A signal must never appear without being the actual
                # designated owner (seat 0). Only seat 0 is coded.
            self.assertEqual(counts["primary"], 20754)
            self.assertEqual(counts["secondary_true"], 13905)
            self.assertEqual(counts["secondary_false"], comb(6,5))
            self.assertEqual(counts["ordinary_secondary"],
                             {8:120, 9:6}[secondary])
            self.assertEqual(sum((counts[k] for k in
                                 ("primary","secondary_true","secondary_false"))),
                             34665)

    def test_one_primary_perfect_secondary_six_noisy_and_suppression(self):
        for secondary in (8, 9):
            variant = AlphabetBeaconSix(secondary)
            suppressed = AlphabetBeaconSix(secondary, False)
            for hand in ((1,10,secondary,4,5),
                         (1,secondary,2,4,5),
                         (secondary,secondary,secondary,10,10),
                         (secondary,secondary,10,10,10)):
                ordinary = REBALANCED(hand, 1, (), 0, Random(0))
                changed = variant(hand,1,(),0,Random(0))
                self.assertIn(changed, hand)
                if set(hand) == {secondary,10}:
                    self.assertEqual(changed,secondary)
                    self.assertNotIn(1,hand)
                if ordinary == 1 and hand.count(1) == 1 and 10 in hand:
                    self.assertEqual(changed,10)
                if ordinary == 1 and hand.count(1) == 1 and 10 not in hand:
                    self.assertEqual(changed,secondary)
            with self.assertRaises(ValueError):
                AlphabetBeaconSix(7)
            self.assertIn(suppressed((secondary,secondary,secondary,10,10),
                                      1,(),0,Random(0)),(secondary,10))

    def test_no_hidden_hands_or_postdeal_messages_and_real_physical_replay(self):
        for players in (4,5,6):
            policy = AlphabetBeaconSix(8) if players == 6 else control(players)
            for seed in range(219600000,219600080):
                hands = deal(players,Random(seed))
                won,history = play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,history)>10,won)
                self.assertEqual(len({v for h in hands for v in h}),10)
                if players == 4:
                    self.assertEqual(sorted(map(len,hands)),[7,7,8,8])
                for r,(_,moves,_) in enumerate(history):
                    self.assertEqual(tuple(p for p,_ in moves),
                                     tuple(p for p,h in enumerate(hands)
                                           if len(h)>r))
                if players == 6 and history[0][1][0][1] in (8,10):
                    if hands[0].count(1) == 1 and history[0][2] == 1:
                        self.assertEqual(dict(history[1][1])[0],1)
                        self.assertEqual(sum(v==1 for _,v in history[1][1]),1)

    def test_uninformative_noiseless_primary_and_legal_exception(self):
        candidate = AlphabetBeaconSix(8)
        hand = (8,8,10,10)
        history = ((1,((0,8),(1,3),(2,4),(3,5),(4,6),(5,7)),1),)
        self.assertIn(candidate(hand,1,history,0,Random(0)), hand)
        # A 10 opening *always* implies the owner has one remaining 1.
        initial = (1,8,10,4,6)
        if REBALANCED(initial,1,(),0,Random(0)) == 1:
            self.assertEqual(candidate(initial,1,(),0,Random(0)),10)
        # Secondary suppression alone does not create a second public lock.
        self.assertNotEqual(candidate(hand,1,history,2,Random(0)),1)

    def test_small_paired_study_reproducible(self):
        first=cohort(220600000,80,audit=10)
        second=cohort(220600000,80,audit=10)
        self.assertEqual(first,second)


if __name__ == "__main__":
    unittest.main()
