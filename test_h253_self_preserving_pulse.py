"""H253 original one-card source skepticism and exhaustive private safety."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random
from game import deal,play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h245_one_round_channel import advance,remaining_after
from h251_zero_cost_noisy import noisy_action
from h253_self_preserving_pulse import safe_positive_action,exact_private_census

class H253Tests(unittest.TestCase):
    def test_exact_bounded_522352(self):
        self.assertEqual(exact_private_census(),
            {"H251_true":19992,"H253_true":51860,
             "new_true_messages":31868,
             "same_false_messages":4194,"triples":522352})
    def test_sharp_source_private_examples(self):
        self.assertEqual(safe_positive_action((1,2,3,7),3,2),1)
        self.assertEqual(noisy_action((1,2,3,7),3,2),2)
        self.assertEqual(safe_positive_action((1,1,4,5),3,1),1)
        self.assertEqual(safe_positive_action((1,1,4,5),3,4),4)
        self.assertEqual(safe_positive_action((1,2,3,7),3,3),3)
    def test_4_5_6_original_counting_and_no_future_rank_expenditure(self):
        seen=0
        new_messages=0
        for p in (4,5,6):
            for j in range(20):
                seed=1763100000+500*p+j
                hands=deal(p,Random(seed))
                won,history=play(hands,champion_standard(p),
                     Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(bool(independent_replay(hands,history)>10),bool(won))
                if len(history)<2 or history[1][0]<3:continue
                t,row,after=history[1]
                own=remaining_after(hands,history[:1])
                actions=[]
                for seat,a in row:
                    b=safe_positive_action(own[seat],t,a)
                    self.assertIn(b,own[seat])
                    self.assertEqual(a>=t,b>=t)
                    self.assertFalse(b==1 and t not in own[seat]
                                     and any(1<v<t for v in own[seat]))
                    new_messages+=int(b==1 and noisy_action(own[seat],t,a)!=1)
                    actions.append(b)
                self.assertEqual(advance(t,actions),after)
                seen+=1
        self.assertGreater(seen,5)
        self.assertGreaterEqual(new_messages,0)

if __name__=="__main__":
    unittest.main()
