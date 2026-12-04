"""Independent, exhaustive five-channel first-round codeword audit.

This file intentionally does NOT import the CandidateBook implementation
for its counting logic. It reconstructs the first-round rule from the
published ownership row, then separately checks parity on many physical
hands to detect mistaken transcription. Only six-player STANDARD.
"""
import unittest
from collections import Counter
from itertools import combinations
from random import Random

from rebalanced_six import RebalancedSix


ROW=(0,4,2,5,1,5,5,5,2,3)
DECK=tuple(v for v in range(1,11) for _ in range(3))


def independent_first_round(hand, player):
    counts=Counter(hand)
    certified=tuple(v for v in (1,2,3) if counts[v]==3)
    if certified:
        return certified[0]
    owned=tuple(v for v in range(1,11) if counts[v] and ROW[v-1]==player)
    return owned[0] if owned else min(hand)


class FiveCodewordTheoremTests(unittest.TestCase):
    def test_exact_physical_hand_counts(self):
        natural=[0]*6
        triggers=[0]*6
        total=0
        for idx in combinations(range(30),5):
            hand=tuple(DECK[i] for i in idx)
            total+=1
            for player in range(6):
                choice=independent_first_round(hand,player)
                natural[player]+=int(choice==10)
                if player==0:
                    triggers[player]+=int(choice==1 and hand.count(1)==1
                                          and 10 in hand)
                if player==4:
                    triggers[player]+=int(choice==2 and hand.count(2)==1
                                          and 10 in hand)
        self.assertEqual(total,142506)
        self.assertEqual(natural,[0,0,0,61551,0,0])
        self.assertEqual(triggers,[20754,0,0,0,20754,0])

    def test_independent_codebook_matches_real_engine(self):
        actual=RebalancedSix()
        for seed in range(203600000,203600300):
            sample=Random(seed).sample(range(30),5)
            hand=tuple(DECK[i] for i in sample)
            for p in range(6):
                got=actual(hand,1,(),p,Random(0))
                expected=independent_first_round(hand,p)
                self.assertEqual(got,expected,(seed,p,hand))


if __name__=="__main__":
    unittest.main()
