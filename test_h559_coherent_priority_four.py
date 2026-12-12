"""Skeptical H559 full-game FOUR policy-conditioned posterior original-deck tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h384_early_slot_coherent_four import H384Opening
from h558_private_priority_validation import priority_pick
from h559_coherent_priority_four import H559Opening,H559CoherentFour,h559_plan,trial

class H559Tests(unittest.TestCase):
    def test_first_row_is_frozen_private_priority(self):
        for seed in range(40):
            hands=deal(4,Random(20414000000+seed))
            for seat,hand in enumerate(hands):
                action=H559Opening()(tuple(hand),1,(),seat,Random(0))
                self.assertEqual(action,priority_pick(hand,seat,4))
                self.assertIn(action,hand)

    def test_later_early_policy_is_original_reference(self):
        for seed in range(10):
            hands=deal(4,Random(20414010000+seed))
            _,history=play(hands,H559CoherentFour("min"),
                           Random(seed+10000000),trace=True)
            for row in range(1,min(6,len(history))):
                for seat,card in history[row][1]:
                    residual=list(hands[seat])
                    for earlier in history[:row]:
                        residual.remove(dict(earlier[1])[seat])
                    self.assertEqual(card,H384Opening()(
                        tuple(residual),history[row][0],tuple(history[:row]),
                        seat,Random(0)))

    def test_actual_own_support_and_final_replay(self):
        for seed in range(25):
            original=deal(4,Random(20414020000+seed))
            won,hist=play(original,H559CoherentFour("bayes"),
                          Random(seed+10000000),trace=True)
            self.assertEqual(independent_replay(original,hist)>10,won)
            self.assertTrue(won or len(hist)==7)
            if len(hist)==7:
                public=hist[:6]
                leftover=[list(h) for h in original]
                for _before,moves,_after in public:
                    for seat,v in moves:leftover[seat].remove(v)
                if public[-1][2]<=10:
                    tables,info=h559_plan(tuple(public))
                    self.assertTrue(0 <= info[2] <= info[1], msg=info)
                    for seat in (0,1):
                        self.assertIn(tuple(sorted(leftover[seat])),tables[seat])

    def test_frozen_original_small_cohort(self):
        result=trial(20413800000,4,4)
        self.assertEqual(result["n"],4)
        self.assertTrue(result["changed_policy_conditioned_final_posterior"])
        self.assertEqual(result["games"],4)

if __name__=="__main__":
    unittest.main()
