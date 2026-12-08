"""Skeptical H265 original-game and independent mathematics tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h265_rank_mutex_standard import (H265Coherent,H265Opening,trigger,
    prior_trigger,privileged,mutex_action,h265_five_plan,CUT)

class H265Tests(unittest.TestCase):
    def test_private_physical_unique_target_guarantee(self):
        # Capacity three at earlier cuts, two surviving copies, owner >=1.
        for players in (5,6):
            for mode in ("rotate","after_spender"):
                for owner_copies in (1,2):
                    for other in range(players):
                        if other==0 and owner_copies==1:continue
                        hands=[[1,2,3] for _ in range(players)]
                        hands[0][:owner_copies]=[9]*owner_copies
                        if owner_copies==1:
                            hands[other][0]=9
                        outcome=[]
                        for seat,hand in enumerate(hands):
                            intended=9 if 9 in hand else 1
                            action=mutex_action(tuple(hand),intended,seat,0,9)
                            self.assertIn(action,hand)
                            outcome.append(action)
                        self.assertEqual(Counter(outcome)[9],1)
    def test_no_changes_before_third_last_and_correct_counts(self):
        for players in (5,6):
            for seed in range(3):
                physical=deal(players,Random(1840000000+players*100+seed))
                for mode in ("rotate","after_spender"):
                    won,history=play(physical,H265Coherent(players,mode),
                        Random(seed+10000000),cards_per_turn=1,trace=True)
                    self.assertEqual(independent_replay(physical,history)>10,won)
                    for turn,(_t,moves,_after) in enumerate(history):
                        self.assertEqual(tuple(s for s,_ in moves),tuple(range(players)))
    def test_reconstructed_changed_five_support(self):
        # Exact original-posterior planner must be compatible with the actual
        # OWN cards from an original game, not invented original rank worlds.
        for seed in range(20):
            hands=deal(5,Random(1841500000+seed))
            for mode in ("rotate","after_spender"):
                won,history=play(hands,H265Coherent(5,mode),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                if len(history)>4 and prior_trigger(5,history[:4]):
                    tables,_mass,_stats=h265_five_plan(history[:4],mode)
                    if tables:
                        remain=[list(h) for h in hands]
                        for _,moves,_ in history[:4]:
                            for s,v in moves:remain[s].remove(v)
                        for s in range(5):
                            own=tuple(sorted(remain[s]))
                            self.assertIn(own,tables[s])
    def test_reference_is_not_falsely_original_champion(self):
        self.assertEqual(CUT,{5:3,6:2})
        self.assertFalse(trigger(6,3,()))
        self.assertFalse(trigger(5,9,()))
        with self.assertRaises(ValueError):
            H265Coherent(4)
if __name__=="__main__":unittest.main()
