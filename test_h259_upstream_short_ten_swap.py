"""H259 skeptical physical, attributable, nonleaking offline target10 swap checks."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h220_coherent_guard_four import H220CoherentFour
from final_round_reservation import independent_replay
from h259_upstream_short_ten_swap import (
    counterfactual_short_ten_swap, cohort, STARTS)
from h258_slot_bias_census import classify_allocation,terminal_residual_hands


class H259Skeptics(unittest.TestCase):
    def test_known_frozen_original_forced_short_collision(self):
        seed=1781400031 # H258 independent original-physical short+short witness
        hands=deal(4,Random(seed))
        won,trace=play(hands,H220CoherentFour(),Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
        self.assertFalse(won)
        self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
        self.assertEqual(Counter(v for h in hands for v in h),
                         Counter({v:3 for v in range(1,11)}))
        self.assertEqual(trace[6][0],10)
        self.assertEqual(classify_allocation(4,tuple(
            h.count(10) for h in terminal_residual_hands(hands,trace[:6]))),
            "both_short_forced")
        for seat in (2,3):
            changed,history=counterfactual_short_ten_swap(hands,trace,seat)
            self.assertEqual(history[:5],trace[:5])
            self.assertEqual(independent_replay(hands,history)>10,changed)
            self.assertEqual(dict(history[5][1])[seat],10)
            self.assertEqual(tuple(p for p,_ in history[5][1]),(0,1,2,3))
        with self.assertRaises(ValueError):
            counterfactual_short_ten_swap(hands,trace,0)

    def test_original_source_seeds_and_repeatability(self):
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1,2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],1201)
        for start in STARTS:
            a=cohort(start,2)
            b=cohort(start,2)
            self.assertEqual(a,b)


if __name__=="__main__":
    unittest.main()
