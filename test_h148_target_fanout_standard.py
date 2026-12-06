"""Skeptical H148 target sponsor fanout and source-engine regression tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h148_target_fanout_standard import (
    MODES, TargetFanout, detour, sponsors, first_public_death)
from h134_prefix_ceiling_standard import CUT
from final_round_reservation import independent_replay
from standard_champions import pre_h160_standard


class H148Tests(unittest.TestCase):
    def test_public_sponsors_are_distinct_and_rotate(self):
        for players in (4,5,6):
            for target in range(1,11):
                for rnd in range(CUT[players]):
                    for fanout in (2,3):
                        seats=sponsors(target,rnd,players,fanout)
                        self.assertEqual(len(set(seats)),fanout)
                        self.assertEqual(seats[0],(target-1+rnd)%players)
                        self.assertTrue(all(0<=p<players for p in seats))

    def test_do_not_defer_a_unique_remaining_target(self):
        # Two target copies shown publicly; no possible duplicate target
        # collision remains. Even non-sponsors must attempt it.
        history=((1,((0,2),(1,2),(2,1),(3,7)),1),)
        for players in (4,5,6):
            for mode in MODES:
                self.assertEqual(detour((2,5,8),2,history,0,2,
                                        players,mode),2)

    def test_nontarget_normal_and_single_option_unchanged(self):
        for players in (4,5,6):
            for mode in MODES:
                self.assertEqual(detour((1,4,7),1,(),0,4,
                                        players,mode),4)
                self.assertEqual(detour((1,),1,(),0,1,players,mode),1)

    def test_guard_last_future_rank(self):
        for players in (4,5,6):
            # Public copy-count 2 at future rank 8, target 2 has 3 copies.
            history=((1,((0,8),(1,8),(2,1),(3,4)),2),)
            seat=next(p for p in range(players)
                      if p not in sponsors(2,1,players,2))
            self.assertEqual(detour((2,8,9),2,history,seat,2,
                                    players,"pair_guarded"),9)
            self.assertIn(detour((2,8,9),2,history,seat,2,
                               players,"pair_relay"),(8,9))

    def test_complete_source_replay_and_unequal_four(self):
        for players in (4,5,6):
            for k in range(12):
                seed=916000000+1000*players+k
                physical=deal(players,Random(seed))
                orig_win,original=play(
                    physical,pre_h160_standard(players),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(physical,original)>10),
                                 orig_win)
                self.assertEqual(tuple(map(len,physical)),
                    (8,8,7,7) if players==4 else (30//players,)*players)
                for mode in MODES:
                    strategy=TargetFanout(players,mode)
                    new_win,trace=play(
                        physical,strategy,Random(seed+10000000),
                        trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(physical,trace)>10,new_win)
                    for r,(_t,moves,_a) in enumerate(trace):
                        active=tuple(p for p,h in enumerate(physical)
                                     if len(h)>r)
                        self.assertEqual(tuple(p for p,_v in moves),active)
                    # The acting policy has no argument containing any
                    # contemporaneous opponent hand or opponents' decisions.
                    for p in range(players):
                        self.assertIn(strategy(tuple(physical[p]),1,(),p,
                                               Random(0)),physical[p])

    def test_reject_bad_parameters(self):
        for n,mode in ((3,"pair_relay"),(7,"triple_relay"),(5,"oracle")):
            with self.assertRaises(ValueError):TargetFanout(n,mode)
        with self.assertRaises(ValueError):
            sponsors(1,0,3,2)
        with self.assertRaises(ValueError):
            detour((2,3),2,(),0,9,6,"pair_relay")
        with self.assertRaises(ValueError):
            detour((2,3),2,(),7,2,6,"pair_relay")

    def test_public_rank_death_certificate(self):
        self.assertEqual(first_public_death(
            ((1,((0,1),(1,1),(2,1)),1),)),1)
        self.assertIsNone(first_public_death(
            ((1,((0,1),),2),)))


if __name__=="__main__":
    unittest.main()
