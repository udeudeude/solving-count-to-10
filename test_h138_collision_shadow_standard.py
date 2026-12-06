"""H138 skeptical separation of legal policy and offline shadow auditor."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT, advance, common_prefix
from h138_collision_shadow_standard import (
    MODES, alternative, cohort, one_round_shadow, owner)
from h137_fatal_collision_standard import public_death
from standard_champions import pre_h160_standard, pre_h141_five


class H138Skeptic(unittest.TestCase):
    def test_owner_rotates_and_uses_only_public_time(self):
        for players in (4, 5, 6):
            for rank in range(1, 11):
                self.assertEqual(len({owner(rank,r,players)
                                      for r in range(players)}),players)
                self.assertEqual(owner(rank,0,players),(rank-1)%players)

    def test_obsolete_detour_is_deterministic_and_private(self):
        history=((1, ((0,1),(1,2),(2,3),(3,4),(4,5),(5,6)), 2),)
        # A last-copy normal 8 is deferred to already-obsolete 1.
        history2=history+((2, ((0,8),(1,8),(2,7),(3,5),(4,4),(5,3)), 2),)
        for mode in MODES:
            first=alternative((1,7,8,9),2,history2,3,8,6,mode)
            second=alternative(tuple(reversed((1,7,8,9))),
                               2,history2,3,8,6,mode)
            self.assertEqual(first,second)
            self.assertIn(first,(1,7,8,9))
        self.assertEqual(alternative((1,7,8),2,history2,3,8,6,"last"),1)

    def test_current_target_is_not_suppressed(self):
        for players in CUT:
            for mode in MODES:
                self.assertEqual(alternative((1,2,3,4),2,(),1,2,
                                             players,mode),2)

    def test_original_engine_and_privacy_for_4_5_6(self):
        for players in (4,5,6):
            for i in range(9):
                seed=893000000+1000*players+i
                hands=deal(players,Random(seed))
                if players==4:
                    self.assertEqual(tuple(len(h) for h in hands),(8,8,7,7))
                else:
                    self.assertEqual(tuple(len(h) for h in hands),
                                     (30//players,)*players)
                _target,prefix,_residual=common_prefix(hands,players,seed)
                won,trace=play(hands,(pre_h141_five() if players==5 else pre_h160_standard(players)),
                               Random(seed+10000000),trace=True,
                               cards_per_turn=1)
                self.assertEqual(trace[:len(prefix)],prefix)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                for mode in MODES:
                    metrics,witness=one_round_shadow(
                        players,hands,prefix,mode)
                    self.assertGreaterEqual(metrics["eligible_rounds"],1)
                    self.assertLessEqual(metrics["eligible_rounds"],CUT[players])
                    self.assertGreaterEqual(metrics["changed_seats"],0)
                    self.assertEqual(
                        metrics["baseline_fatal_rounds"],
                        metrics["averted_fatal_rounds"]+
                        metrics["both_fatal_rounds"]+
                        max(0,metrics["baseline_fatal_rounds"]-
                            metrics["averted_fatal_rounds"]-
                            metrics["both_fatal_rounds"]))

    def test_simultaneous_death_recomputed_after_target_change(self):
        current=4
        shown=Counter({4:2, 5:1})
        old=((0,4),(1,5),(2,6),(3,7))
        after,death=public_death(current,shown,old)
        self.assertEqual(after,8)
        self.assertEqual(death,())
        new=((0,2),(1,5),(2,6),(3,7))
        after2,death2=public_death(current,shown,new)
        self.assertEqual(after2,4)
        self.assertEqual(death2,())

    def test_reject_nonprimary_bad_actions_and_unknown_modes(self):
        with self.assertRaises(ValueError):
            alternative((1,2),1,(),0,1,3,"role")
        with self.assertRaises(ValueError):
            alternative((1,2),1,(),0,9,4,"role")
        with self.assertRaises(ValueError):
            alternative((1,2),1,(),0,1,4,"oracle")
        with self.assertRaises(ValueError):
            cohort(3,890000000,2,0)


if __name__ == "__main__":
    unittest.main()
