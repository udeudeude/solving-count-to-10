"""Skeptical exact-prefix and original-engine checks for H150 oracle study."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h134_prefix_ceiling_standard import CUT,omniscient_two_rounds
from h139_coherent_collision_standard import CoherentCollisionStandard
from h148_target_fanout_standard import TargetFanout,MODES
from h150_fanout_prefix_ceiling import (
    opening_only,fatal_public_rank)
from standard_champions import pre_h160_standard
from final_round_reservation import independent_replay


class H150SourceSkeptic(unittest.TestCase):
    def test_prefix_exact_original_source_agreement(self):
        for players in (4,5,6):
            base=CoherentCollisionStandard(players,
                  "last" if players==5 else "untouched")
            arms=(base,*(TargetFanout(players,m) for m in MODES))
            for j in range(14):
                seed=917000000+players*1000+j
                hands=deal(players,Random(seed))
                champion_win,champion_trace=play(
                    hands,pre_h160_standard(players),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,champion_trace)>10,
                                 champion_win)
                for index,policy in enumerate(arms):
                    target,prefix,residual=opening_only(hands,players,policy)
                    new_win,source=play(
                        hands,policy,Random(seed+10000000),
                        trace=True,cards_per_turn=1)
                    self.assertEqual(source[:len(prefix)],prefix)
                    self.assertEqual(independent_replay(hands,source)>10,
                                     new_win)
                    feasible=omniscient_two_rounds(target,residual)
                    self.assertTrue(not new_win or feasible)
                    self.assertTrue(not fatal_public_rank(target,prefix)
                                    or not feasible)
                    if index==0:
                        self.assertEqual(champion_trace[:len(prefix)],prefix)
                    if target<=10:
                        self.assertEqual(len(prefix),CUT[players])
                        self.assertTrue(all(len(h)<=2 for h in residual))
                        if players==4:
                            self.assertEqual(tuple(map(len,residual)),(2,2,1,1))
                self.assertEqual(
                    tuple(map(len,hands)),
                    (8,8,7,7) if players==4 else (30//players,)*players)

    def test_public_depletion_witness(self):
        self.assertTrue(fatal_public_rank(
            1,((1,((0,1),(1,1),(2,1),(3,7)),1),)))
        self.assertFalse(fatal_public_rank(
            11,((1,((0,1),),11),)))

    def test_reject_unsupported_variant(self):
        with self.assertRaises(ValueError):
            opening_only(((1,2),(3,4)),3,lambda *_:1)


if __name__=="__main__":
    unittest.main()
