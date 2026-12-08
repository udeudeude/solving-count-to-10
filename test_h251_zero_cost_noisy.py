"""H251: exhaustively verify truth of disjunction and physical trajectory safety."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random
from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h245_one_round_channel import advance, remaining_after
from h251_zero_cost_noisy import noisy_action, independent_private_census

class H251Tests(unittest.TestCase):
    def test_exhaustive_bounded_hands_and_all_possible_baselines(self):
        checked = 0
        changes = 0
        for size in (4,5,6,7):
            for hand in combinations_with_replacement(range(1,11),size):
                c=Counter(hand)
                if c[1]>2 or c[2]>2 or max(c.values())>3:
                    continue
                for t in range(3,11):
                    for baseline in set(hand):
                        action=noisy_action(hand,t,baseline)
                        self.assertIn(action,hand)
                        if action != baseline:
                            self.assertEqual(baseline,1)
                            self.assertLess(action,t)
                            changes+=1
                        if action==1:
                            self.assertTrue(t in hand or
                                not any(1<v<t for v in hand))
                        if baseline>=t:
                            self.assertEqual(action,baseline)
                        checked+=1
        self.assertGreater(checked,100000)
        self.assertGreater(changes,10000)
    def test_private_census(self):
        self.assertEqual(independent_private_census(),
            {"ambiguous_one_no_spare":4194,
             "ineligible_baseline_one":29184,
             "safe_obsolete_suppression":24990})
    def test_original_complete_one_card_physical_prefix(self):
        qualified = 0
        for players in (4,5,6):
            for j in range(16):
                seed=1758100000+players*100+j
                hands=deal(players,Random(seed))
                win,history=play(hands,champion_standard(players),
                                 Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(bool(independent_replay(hands,history)>10),bool(win))
                if len(history)<2 or history[1][0]<3:
                    continue
                qualified+=1
                t, row, after=history[1]
                own=remaining_after(hands,history[:1])
                proposals=[]
                for seat,baseline in row:
                    a=noisy_action(own[seat],t,baseline)
                    self.assertIn(a,own[seat])
                    proposals.append(a)
                self.assertEqual(advance(t,proposals),after)
        self.assertGreater(qualified,5)

if __name__=="__main__":
    unittest.main()
