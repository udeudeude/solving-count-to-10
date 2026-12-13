"""Skeptical tests of TWO-row SIX original-policy common public belief.

The count's reference measure is INITIAL 30-card shuffles, not the
leftover-deck exposure distribution. The actual dealt opponents' cards
are accessed only by the OFFLINE audit, never by the proposed legal actor.
"""
import unittest
from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import factorial, prod

from campaign_public_belief_preflight import (
    SEEDS, MAX_STATES, candidates, exact_compatible_count,
    original_prefix, case,
)


class PublicBeliefSkeptics(unittest.TestCase):
    def test_six_slots_exact_unrestricted_rank_sequences(self):
        counts=(3,3)+(0,)*8
        opts=candidates(counts)
        self.assertEqual(opts, ((1,1,1),(1,1,2),(1,2,2),(2,2,2)))
        weighted, states, cap=exact_compatible_count(counts,(opts,opts),cap=500)
        independent=len(set(permutations((1,1,1,2,2,2))))
        self.assertFalse(cap)
        self.assertEqual(weighted, independent)
        self.assertEqual(weighted, 20)

    def test_selected_prior_weight_differs_from_exposure_weight(self):
        # Two earlier observed actions per seat are part of the ORIGINAL
        # private initial hand. For (1,1,2) plus shown (1,2), original
        # counts are (3,2), weight = 5! / (3!*2!) = 10.
        tri=(1,1,2)
        shown=Counter((1,2))
        raw=shown+Counter(tri)
        independent=factorial(5)//prod(factorial(k) for k in raw.values())
        self.assertEqual(independent,10)
        # A residual-only 3-card hand would instead have 3 permutations.
        residual=factorial(3)//prod(factorial(k) for k in Counter(tri).values())
        self.assertEqual(residual,3)
        self.assertNotEqual(independent,residual)

    def test_cap_is_explicit_not_infeasibility(self):
        counts=(3,3)+(0,)*8
        opts=candidates(counts)
        total, states, capped=exact_compatible_count(
            counts,(opts,opts),cap=1)
        self.assertTrue(capped)
        self.assertIsNone(total)
        self.assertGreater(states,1)

    def test_original_true_hands_are_supported_without_hidden_peeking(self):
        checked=0
        for seed in SEEDS[:3]:
            prefix, true_hands, _=original_prefix(seed)
            if prefix is not None:
                self.assertEqual(len(prefix),2)
                self.assertEqual(tuple(map(len,true_hands)),(3,)*6)
                outcome=case(seed,cap=100)
                self.assertTrue(outcome["actual_private_hands_in_support"])
                self.assertLessEqual(outcome["states_seen"],101)
                checked+=1
        self.assertGreater(checked,0)

    def test_six_player_only_no_qualification_holds(self):
        self.assertEqual(len(SEEDS),6)
        self.assertEqual(len(set(SEEDS)),6)
        self.assertEqual(MAX_STATES,20000)


if __name__=="__main__":
    unittest.main()
