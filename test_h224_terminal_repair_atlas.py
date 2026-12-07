"""H224 skeptical tests: exact two-round oracle, original physical engine, no live leak."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h223_certified_veto_standard import CUT, SIZES, frozen_champion, STARTS
from h224_terminal_repair_atlas import (
    independent_advance, terminal_finish, exact_repair_atlas,
    residual_after_public, cohort)


class H224Skeptic(unittest.TestCase):
    def test_advance_collision_semantics(self):
        self.assertEqual(independent_advance(3,(3,4,8,9)),5)
        self.assertEqual(independent_advance(3,(3,3,4,5)),3)
        self.assertEqual(independent_advance(3,(3,4,4,5)),4)
        self.assertEqual(independent_advance(9,(9,10,1,2)),11)
        self.assertEqual(independent_advance(10,(10,10,9,8)),10)

    def test_repair_atlas_exhaustive_small_witness(self):
        residual=((9,10),(3,4),(1,2),(5,6))
        self.assertTrue(terminal_finish(9,residual,(9,3,1,5)))
        self.assertFalse(terminal_finish(9,residual,(10,3,1,5)))
        atlas=exact_repair_atlas(9,residual,
                                 (10,3,1,5),(9,3,1,5))
        self.assertGreater(atlas["winning_joint_choices"],0)
        self.assertEqual(atlas["min_champion_changes"],1)
        self.assertEqual(atlas["min_veto_changes"],0)
        self.assertRaises(ValueError,terminal_finish,9,residual,(8,3,1,5))
        self.assertRaises(ValueError,exact_repair_atlas,9,residual,
                          (8,3,1,5),(9,3,1,5))

    def test_one_real_original_game_each_count(self):
        for p in (4,5,6):
            found=False
            for j in range(12):
                seed=1540400000+p*100+j
                physical=deal(p,Random(seed))
                self.assertEqual(tuple(map(len,physical)),SIZES[p])
                won,trace=play(physical,frozen_champion(p),
                               Random(seed+10000000),trace=True,
                               cards_per_turn=1)
                self.assertEqual(independent_replay(physical,trace)>10,won)
                for rnd,(_before,moves,_after) in enumerate(trace):
                    expected=tuple(i for i,h in enumerate(physical)
                                   if len(h)>rnd)
                    self.assertEqual(tuple(s for s,_ in moves),expected)
                if len(trace)<=CUT[p]:
                    continue
                found=True
                left=residual_after_public(physical,trace[:CUT[p]])
                pick=tuple(x for _,x in trace[CUT[p]][1])
                target=trace[CUT[p]][0]
                self.assertEqual(terminal_finish(target,left,pick),won)
                atlas=exact_repair_atlas(target,left,pick,pick)
                self.assertEqual(atlas["min_champion_changes"]==0,won)
                break
            self.assertTrue(found)

    def test_frozen_boundary(self):
        for p in (4,5,6):
            self.assertRaises(ValueError,cohort,p,STARTS[p][0]+1000,2)
            self.assertRaises(ValueError,cohort,p,STARTS[p][0],501)


if __name__ == "__main__":
    unittest.main()
