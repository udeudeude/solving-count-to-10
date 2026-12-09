"""H355 skeptical rules, original deal privacy and physical invariant tests."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h355_rank_four_firebreak import (
    ROLES,MODES,STARTS,CAPACITIES,first_card,cohort,OpeningThenNaive
)

class H355Tests(unittest.TestCase):
    def test_private_rank_four_monopoly_and_no_hidden_hand_leak(self):
        # Exhaust ALL physically possible own-hand rank multisets per seat.
        for players in (4,5,6):
            a,b,c,idle=ROLES[players]
            for seat,size in enumerate(CAPACITIES[players]):
                for hand in combinations_with_replacement(range(1,11),size):
                    if max(Counter(hand).values())>3:
                        continue
                    for mode in MODES:
                        choice=first_card(hand,seat,players,mode)
                        self.assertIn(choice,hand)
                        self.assertEqual(choice,first_card(tuple(reversed(hand)),
                                                          seat,players,mode))
                        if mode=="baseline_min4" or choice!=4:
                            continue
                        nominee=a if mode=="busy_cycle5" else idle
                        self.assertTrue(hand.count(4)>=2 or seat==nominee)
        # By pigeonhole on three copies per rank, a 4 triple would require
        # three singleton claimants, but at most ONE rank4 nominee exists.

    def test_original_first_row_is_valid_and_protected(self):
        for players in (4,5,6):
            for seed in range(150):
                original=deal(players,Random(15135500000+players*1000+seed))
                for mode in MODES:
                    actions=tuple((p,first_card(tuple(h),p,players,mode))
                                  for p,h in enumerate(original))
                    self.assertTrue(all(v in original[p] for p,v in actions))
                    counted=Counter(v for _,v in actions)
                    after=1
                    while after<=10 and counted[after]==1:
                        after+=1
                    self.assertEqual(independent_replay(original,
                        ((1,actions,after),)),after)
                    if mode!="baseline_min4":
                        self.assertTrue(all(counted[rank]<=2 for rank in range(1,5)))
                    else:
                        self.assertTrue(all(counted[rank]<=2 for rank in (1,2,3)))

    def test_complete_original_games_have_exact_standard_horizon(self):
        for players in (4,5,6):
            for mode in MODES:
                for seed in range(8):
                    original=deal(players,Random(15135510000+players*100+seed))
                    won,history=play(original,OpeningThenNaive(players,mode),
                                     Random(seed),trace=True,cards_per_turn=1)
                    self.assertEqual(won,independent_replay(original,history)>10)
                    self.assertLessEqual(len(history),min(CAPACITIES[players]))
                    if not won:
                        self.assertEqual(len(history),min(CAPACITIES[players]))
                    for _,moves,_ in history:
                        self.assertEqual(tuple(p for p,_ in moves),
                                         tuple(range(players)))

    def test_immutable_seeds_and_small_physical_cohort(self):
        for players in (4,5,6):
            outcome=cohort(players,STARTS[players][0],3,2)
            self.assertEqual(outcome["games"],3)
            self.assertEqual(outcome["full_games"],2)
            self.assertEqual(outcome["counts"]["games"],3)
            with self.assertRaises(ValueError):
                cohort(players,STARTS[players][0]+1,2,2)
            with self.assertRaises(ValueError):
                cohort(players,STARTS[players][0],2,3)

    def test_invalid_private_inputs_rejected(self):
        with self.assertRaises(ValueError):
            first_card((1,2,3),0,6,"idle_cycle5")
        with self.assertRaises(ValueError):
            first_card((1,2,3,4,5),6,6,"idle_cycle5")
        with self.assertRaises(ValueError):
            first_card((1,2,3,4,5),0,6,"fictional")
        with self.assertRaises(ValueError):
            first_card((1,2,3,4,5),0,3,"idle_cycle5")

if __name__=="__main__":
    unittest.main()
