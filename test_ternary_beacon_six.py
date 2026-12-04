"""Skeptical tests independent of the ternary-beacon search and evaluator."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from ternary_beacon_six import TernaryBeaconSix, cohort
from rebalanced_six import REBALANCED_BOOK, RebalancedSix
from game import deal, play
from final_round_reservation import independent_replay
from reverse_clock import MovingClock
from plurality_rescue import PluralityRescue


DECK = tuple(v for v in range(1,11) for _ in range(3))
ROW = (0,4,2,5,1,5,5,5,2,3)


def independent_first_turn(hand):
    counts=Counter(hand)
    certified=[x for x in (1,2,3) if counts[x]==3]
    if certified: return certified[0]
    owned=[x for x in range(1,11) if counts[x] and ROW[x-1]==0]
    return owned[0] if owned else min(hand)


class TernaryBeaconSkepticTests(unittest.TestCase):
    def test_exact_all_physical_hands_and_independent_opening_oracle(self):
        self.assertEqual(REBALANCED_BOOK[0],ROW)
        for priority in ((10,9,8),(10,8,9)):
            policy=TernaryBeaconSix(priority)
            counts=Counter()
            for ix in combinations(range(30),5):
                hand=tuple(DECK[i] for i in ix)
                ordinary=independent_first_turn(hand)
                emitted=policy(hand,1,(),0,Random(0))
                self.assertIn(emitted,hand)
                if emitted not in priority:
                    continue
                truth=hand.count(1)==1 and ordinary==1
                counts[(emitted,"true" if truth else "false")]+=1
                if emitted==10:
                    self.assertTrue(truth,"the primary 10 code is perfect")
                if not truth:
                    self.assertTrue(set(hand)<=set(priority),
                                    "a false beacon may occur only without an escape")
            self.assertEqual(counts[(10,"true")],20754)
            self.assertEqual(counts[(10,"false")],0)
            first, second=priority[1:]
            self.assertEqual(counts[(first,"true")],13905)
            self.assertEqual(counts[(second,"true")],8757)
            self.assertEqual(counts[(8,"false")],120)
            self.assertEqual(counts[(9,"false")],6)
            self.assertEqual(sum(counts.values()),43542)
            self.assertEqual(sum(v for (s,k),v in counts.items() if k=="true"),
                             43416)
            self.assertEqual(sum(v for (s,k),v in counts.items() if k=="false"),
                             comb(9,5))

    def test_initial_hand_size_obstructions_cross_variants(self):
        # Two reserved card values hold only six physical cards. Four
        # players receive seven/eight each, so a 2-symbol escape exists.
        self.assertEqual((comb(6,7) if 6>=7 else 0),0)
        self.assertEqual((comb(6,8) if 6>=8 else 0),0)
        self.assertEqual(comb(6,6),1) # FIVE standard: one possible no-escape hand
        self.assertEqual(comb(6,5),6) # SIX standard: six possible hands
        # Three symbols have nine cards, so FOUR also admits obstruction.
        self.assertEqual(comb(9,7),36)
        self.assertEqual(comb(9,8),9)
        self.assertEqual(comb(9,6),84)
        self.assertEqual(comb(9,5),126)

    def test_real_rules_and_no_hidden_cards_in_all_standard_variants(self):
        for players in (4,5,6):
            policy=(PluralityRescue() if players==4
                    else MovingClock(5) if players==5
                    else TernaryBeaconSix())
            for seed in range(230600000,230600060):
                hands=deal(players,Random(seed))
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({x:3 for x in range(1,11)}))
                won, history=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,history)>10,won)
                for i,(_,moves,_) in enumerate(history):
                    self.assertEqual(tuple(p for p,v in moves),
                                     tuple(p for p,h in enumerate(hands)
                                           if len(h)>i))
                if players==6 and history[0][2]==1:
                    announcement=dict(history[0][1]).get(0)
                    if announcement in (8,9,10) and 1 in hands[0]:
                        self.assertEqual(dict(history[1][1])[0],1)
                        self.assertEqual(sum(v==1 for _,v in history[1][1]),1)

    def test_all_rare_no_escape_false_beacons_have_legal_continuation(self):
        for priority in ((10,9,8),(10,8,9)):
            policy=TernaryBeaconSix(priority)
            for ix in combinations(range(9),5):
                hand=tuple((8,8,8,9,9,9,10,10,10)[i] for i in ix)
                code=policy(hand,1,(),0,Random(0))
                self.assertIn(code,(8,9))
                rest=list(hand)
                rest.remove(code)
                history=((1,((0,code),(1,4),(2,5),(3,6),(4,7),(5,3)),1),)
                selection=policy(tuple(rest),1,history,0,Random(0))
                self.assertIn(selection,rest)
                self.assertNotEqual(selection,1)

    def test_short_paired_study_deterministic(self):
        a=cohort(230600100,65,audit=6)
        b=cohort(230600100,65,audit=6)
        self.assertEqual(a,b)

    def test_invalid_priority_rejected(self):
        for priority in ((10,9),(8,9,10),(10,7,8)):
            with self.assertRaises(ValueError):
                TernaryBeaconSix(priority)


if __name__=="__main__":
    unittest.main()
