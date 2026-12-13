"""Skeptical, original-physical safety checks for the H398 dominance campaign."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h398_five_shadow_insurance import H398ShadowFive
from campaign_h398_terminal_dominance import (
    _original_h398_action, dominance_plan, H398DominanceFive,
    terminal_win, cohort, STARTS)


class SkepticalShadowDominance(unittest.TestCase):
    def test_actual_h398_shadow_is_reconstructed_without_opponent_hands(self):
        eligible = 0
        for k in range(12):
            hands = deal(5, Random(20713140000+k))
            won, trace = play(hands, H398ShadowFive(),
                              Random(20723140000+k), trace=True)
            if len(trace) <= 4:
                continue
            eligible += 1
            public = trace[:4]
            remaining = [list(hand) for hand in hands]
            for _before, moves, _after in public:
                for seat, v in moves:
                    remaining[seat].remove(v)
            for seat in range(5):
                own = tuple(sorted(remaining[seat]))
                self.assertEqual(len(own), 2)
                expected = dict(trace[4][1])[seat]
                self.assertEqual(_original_h398_action(public, seat, own),
                                 expected, ("source H398 action mismatch",seat,k))
        self.assertGreater(eligible, 0)

    def test_own_hand_and_public_policy_reproduces_physical_original_game(self):
        for k in range(8):
            seed = 20713150000+k
            hands = deal(5, Random(seed))
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            wold, old = play(hands,H398ShadowFive(),Random(seed+10000000),
                             trace=True)
            wnew, new = play(hands,H398DominanceFive(),Random(seed+10000000),
                             trace=True)
            self.assertEqual(old[:4],new[:4])
            self.assertTrue(wnew or not wold)
            self.assertTrue(wnew or len(new)==6)
            if len(old)>4:
                plans, stats = dominance_plan(old[:4])
                self.assertEqual(stats[-1] == "certified_dominance",bool(plans))
                if plans:
                    self.assertEqual(len(plans),1)
                    self.assertGreater(stats[3],stats[2])

    def test_our_two_round_payoff_obeys_actual_singleton_counting(self):
        hands=((1,10),(2,9),(3,8),(4,7),(5,6))
        self.assertIsInstance(terminal_win(1,hands,(1,2,3,4,5)),bool)
        # First row has target1..5 all singleton; residual 6..10 all singleton.
        self.assertTrue(terminal_win(1,hands,(1,2,3,4,5)))
        self.assertFalse(terminal_win(1,hands,(10,9,8,7,6)))

    def test_only_registered_original_cheap_killer_seeds(self):
        with self.assertRaises(ValueError):
            cohort(12345,1)


if __name__=="__main__":
    unittest.main()
