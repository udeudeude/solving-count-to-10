"""H266 independent original one-card, public-information and theorem checks."""
import unittest
from random import Random
from collections import Counter

from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h265_rank_mutex_standard import mutex_action
from h266_public_nominator_census import (
    CUT,SEEDS,MODES,SIZES,eligible,public_nominees,counted_after,observe)


class H266SkepticalTests(unittest.TestCase):
    def test_actual_original_one_card_and_alternating_hand_sizes(self):
        for players in (4,5,6):
            for seed in range(4):
                physical=deal(players,Random(1854000000+100*players+seed))
                self.assertEqual(tuple(map(len,physical)),SIZES[players])
                self.assertEqual(Counter(v for h in physical for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                win,trace=play(physical,champion_standard(players),
                               Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,trace)>10,win)
                for _,moves,_ in trace:
                    self.assertEqual(len({seat for seat,_ in moves}),len(moves))
                if eligible(players,trace):
                    diagnostics=observe(players,physical,trace,win,seed)
                    self.assertEqual(tuple(diagnostics),MODES)
                    for d in diagnostics.values():
                        self.assertIn(d["target_unique"],(0,1))
                        self.assertIn(d["target_absent"],(0,1))
    def test_nominees_see_only_public_cards(self):
        for p in (4,5,6):
            cut=CUT[p]
            t=6
            # A synthetic public history with precisely one attributable 6.
            prefix=[(1,tuple((s,2) for s in range(p)),2)
                    for _ in range(cut)]
            prefix[0]=(1,tuple((s,6 if s==1 else 2) for s in range(p)),2)
            owners=public_nominees(p,t,tuple(prefix))
            self.assertEqual(tuple(owners),MODES)
            self.assertEqual(owners["same_spender"],1)
            self.assertEqual(owners["after_spender"],2%p)
            self.assertEqual(owners["before_spender"],0)
            self.assertTrue(all(0<=s<p for s in owners.values()))
            # Deliberately no hands argument: can never inspect private allocation.
            self.assertEqual(owners,public_nominees(p,t,tuple(prefix)))
            with self.assertRaises(ValueError):
                public_nominees(p,t,tuple(prefix[:-1]))
    def test_five_six_mutex_exact_for_all_two_target_allocations(self):
        t=9
        for p in (5,6):
            for owner in range(p):
                for a in range(p):
                    for b in range(a,p):
                        hands=[[2,3,4] for _ in range(p)]
                        hands[a][0]=t
                        if a==b: hands[a][1]=t
                        else: hands[b][0]=t
                        source=[t if t in h else h[0] for h in hands]
                        altered=[mutex_action(tuple(hand),move,seat,owner,t)
                                 for seat,(hand,move) in enumerate(zip(hands,source))]
                        for hand,v in zip(hands,altered):
                            self.assertIn(v,hand)
                        self.assertEqual(altered.count(t),int(t in hands[owner]))
    def test_uniform_lottery_upper_bound_is_at_most_two_over_players(self):
        for p in (4,5,6):
            for a in range(p):
                for b in range(a,p):
                    exact=sum((a==owner or b==owner) for owner in range(p))/p
                    self.assertEqual(exact,(1 if a==b else 2)/p)
                    self.assertLessEqual(exact,2/p)
    def test_public_target_counting_collision(self):
        self.assertEqual(counted_after(7,((0,7),(1,7),(2,8))),7)
        self.assertEqual(counted_after(7,((0,7),(1,8),(2,10))),9)
        self.assertEqual(counted_after(10,((0,10),)),11)
        self.assertEqual(counted_after(10,((0,10),(1,10))),10)

if __name__=="__main__":
    unittest.main()
