"""Independent skeptical H414 source tests, no real opponent hand in policy."""
import unittest
from collections import Counter
from random import Random
from unittest.mock import patch

from game import deal, play
from final_round_reservation import independent_replay
from h396_five_early_window import H396Five
from h398_five_shadow_insurance import H398ShadowFive
from h414_counterfactual_winning_support_five import (
    H414SupportFive, old_winning_support, STARTS, SUPPORT_CAP)
from standard_champions import pre_h408_five


class H414Tests(unittest.TestCase):
    def test_seed_freeze_and_cap(self):
        self.assertEqual(STARTS, (20405600000, 20405610000))
        self.assertEqual(SUPPORT_CAP, 1000)

    def test_physics_and_h216_winner_transcript_invariance(self):
        for seed in range(20405600000, 20405600012):
            cards = deal(5, Random(seed))
            self.assertEqual(tuple(map(len, cards)), (6,)*5)
            self.assertEqual(Counter(x for h in cards for x in h),
                             Counter({x:3 for x in range(1,11)}))
            traces = {}
            for name, policy in (("old", pre_h408_five()),
                                 ("shadow", H398ShadowFive()),
                                 ("new", H414SupportFive()),
                                 ("bayes", H396Five("bayes"))):
                victory, trace = play(cards, policy, Random(seed+10000000),
                                       trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(cards, trace)>10, victory)
                self.assertTrue(victory or len(trace)==6)
                traces[name] = (victory,trace)
            self.assertEqual(traces["shadow"][1][:4], traces["new"][1][:4])
            self.assertEqual(traces["bayes"][1][:4], traces["new"][1][:4])
            if traces["old"][0]:
                self.assertEqual(traces["old"][1], traces["new"][1])

    def test_support_contains_actual_h216_winning_private_pairs(self):
        found=0
        for seed in range(20405600000,20405600025):
            cards=deal(5,Random(seed))
            won,trace=play(cards,pre_h408_five(),Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            if not won or len(trace)<5:
                continue
            public=trace[:4]
            support,worlds,mode=old_winning_support(public)
            if support is None:
                self.assertEqual(mode,"uncertain_over_cap")
                self.assertGreater(worlds,SUPPORT_CAP)
                continue
            self.assertEqual(mode,"exact")
            left=[list(h) for h in cards]
            for _before,moves,_after in public:
                for seat,rank in moves: left[seat].remove(rank)
            for seat in range(5):
                self.assertIn(tuple(sorted(left[seat])),support[seat],
                              (seed,seat,"counterfactual winning support"))
            found+=1
        self.assertGreater(found,0)

    def test_over_cap_is_conservative(self):
        public=None
        for seed in range(20405600000,20405600015):
            cards=deal(5,Random(seed))
            _won,trace=play(cards,pre_h408_five(),Random(seed+10000000),
                            trace=True,cards_per_turn=1)
            if len(trace)>4 and trace[3][2] <= 10:
                public=trace[:4]
                break
        self.assertIsNotNone(public)
        with patch("h414_counterfactual_winning_support_five.SUPPORT_CAP",0):
            # Cache must be explicitly cleared when overriding bound.
            old_winning_support.cache_clear()
            value,worlds,kind=old_winning_support(public)
            self.assertIsNone(value)
            self.assertGreater(worlds,0)
            self.assertEqual(kind,"uncertain_over_cap")
        old_winning_support.cache_clear()

    def test_invalid_public_history_rejected(self):
        with self.assertRaises(ValueError):
            old_winning_support(((1,((0,1),),2),)*4)


if __name__=="__main__":
    unittest.main()
