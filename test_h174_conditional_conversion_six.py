"""Skeptical checks for H174: legal private state and paired attribution."""
import unittest
from collections import Counter, defaultdict
from random import Random
from game import deal
from h171_first_round_scout import feature
from h172_selfconsistent_six import H172Reference
from h174_conditional_conversion_six import (
    seat_zero_code, first_action_change, record, summary, cohort)
from standard_champions import pre_h126_six

class H174Checks(unittest.TestCase):
    def test_deal_rules_for_every_priority_standard_variant(self):
        for players in (4,5,6):
            sizes = (8,8,7,7) if players==4 else (30//players,)*players
            for seed in range(32):
                hands=deal(players,Random(97400000+players*10000+seed))
                self.assertEqual(tuple(map(len,hands)),sizes)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))

    def test_private_code_depends_only_on_seat_zero_hand(self):
        for seed in range(90):
            hands=deal(6,Random(97401000+seed))
            own=tuple(hands[0])
            normal=pre_h126_six()(own,1,(),0,Random(0))
            self.assertEqual(seat_zero_code(own),feature(own,normal))
            # The auditor itself may know all hands; the *feature* cannot.
            self.assertEqual(seat_zero_code(own),seat_zero_code(
                tuple(reversed(own))))
            for mode in ("learned","far"):
                selected=H172Reference(mode)(own,1,(),0,Random(0))
                self.assertIn(selected,own)
                self.assertEqual(first_action_change(own,mode),
                                 selected!=normal)
        with self.assertRaises(ValueError):
            first_action_change((1,1,2,3,4),"other")

    def test_paired_loss_attribution_and_halfwidth(self):
        rows=defaultdict(Counter)
        k=("target",1,1)
        reference=[False,True,False,True]
        learned=[True,True,False,False]
        far=[False,True,False,True]
        for i in range(4):
            record(rows,k,"champion",reference[i],True,False,i,reference[i])
            record(rows,k,"learned",learned[i],True,i==0,i,reference[i])
            record(rows,k,"far",far[i],True,False,i,reference[i])
        s=summary(rows)[str(k)]
        self.assertEqual(s["n"],4)
        self.assertEqual(s["champion"],2)
        self.assertEqual((s["learned"]["rescues"],s["learned"]["regressions"]),(1,1))
        self.assertEqual(s["learned"]["delta_pp"],0.0)
        self.assertEqual(s["far"]["delta_pp"],0.0)
        self.assertEqual(s["far"]["half95_pp"],0.0)
        self.assertEqual(s["learned"]["rescue_seed"],0)
        self.assertEqual(s["learned"]["regression_seed"],3)

    def test_small_original_engine_replay(self):
        data=cohort(974990000,2,audit=2)
        self.assertEqual(sum(d["n"] for d in data.values()),2)
        for row in data.values():
            self.assertLessEqual(row["champion"],row["champion_feasible"])
            for mode in ("learned","far"):
                self.assertLessEqual(row[mode]["win"],row[mode]["feasible"])

if __name__=="__main__":
    unittest.main()
