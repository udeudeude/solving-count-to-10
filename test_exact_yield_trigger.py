"""Independent full physical-hand enumeration for SIX's first-turn yield gate.

The exact hand count is derived by inclusion-exclusion, not by simulating
the target-yield strategy. Exhausting C(30,5) physically distinct hands
checks the independent combinatorial characterization against the actual
precommitted deterministic RebalancedSix+yield implementation.
"""
import unittest
from itertools import combinations
from math import comb
from random import Random

from rebalanced_six import RebalancedSix
from yield_opening_aware_six import YIELD_REBALANCED


class ExactYieldTriggerTest(unittest.TestCase):
    def test_exact_first_hand_gate_incidence(self):
        copies = tuple(v for v in range(1,11) for _ in range(3))
        base = RebalancedSix()
        eligible = naive = excluded = 0
        for indices in combinations(range(30),5):
            hand = tuple(copies[i] for i in indices)
            if hand.count(1) != 1 or 10 not in hand:
                continue
            naive += 1
            certified_obstruction = (hand.count(2)==3 or hand.count(3)==3)
            ordinary = base(hand,1,(),0,Random(0))
            altered = YIELD_REBALANCED(hand,1,(),0,Random(0))
            # This characterization is independent of the policy code.
            self.assertEqual(ordinary != 1, certified_obstruction)
            self.assertEqual(altered == 10, not certified_obstruction)
            if ordinary != altered:
                eligible += 1
                self.assertEqual((ordinary, altered), (1,10))
            else:
                excluded += 1

        expected_naive = 3*(comb(27,4)-comb(24,4))
        expected_excluded = 2*3*3
        expected_eligible = expected_naive-expected_excluded
        self.assertEqual((naive,excluded,eligible),
                         (20772,18,20754))
        self.assertEqual(eligible, expected_eligible)
        self.assertEqual(comb(30,5),142506)

    def test_forced_hand_witness(self):
        hand = (1,2,2,2,10)
        self.assertEqual(RebalancedSix()(hand,1,(),0,Random(0)),2)
        self.assertEqual(YIELD_REBALANCED(hand,1,(),0,Random(0)),2)
        plain = (1,2,2,3,10)
        self.assertEqual(RebalancedSix()(plain,1,(),0,Random(0)),1)
        self.assertEqual(YIELD_REBALANCED(plain,1,(),0,Random(0)),10)


if __name__=="__main__":
    unittest.main()
