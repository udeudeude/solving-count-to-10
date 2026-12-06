"""H139 skeptical source and posterior-separation checks."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT, common_prefix
from h138_collision_shadow_standard import MODES
from h139_coherent_collision_standard import CoherentCollisionStandard
from standard_champions import pre_h160_standard, pre_h141_five


class H139SourceSkeptic(unittest.TestCase):
    def test_one_card_source_replay_and_original_champion_reference(self):
        for players in (4,5,6):
            for i in range(8):
                seed=894000000+1000*players+i
                physical=deal(players,Random(seed))
                _end,original,_rem=common_prefix(physical,players,seed)
                old_win,old_trace=play(
                    physical,(pre_h141_five() if players==5 else pre_h160_standard(players)),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(old_trace[:len(original)],original)
                self.assertEqual(independent_replay(physical,old_trace)>10,old_win)
                all_modes=("untouched",*MODES)
                for mode in all_modes:
                    policy=CoherentCollisionStandard(players,mode)
                    won,trace=play(physical,policy,Random(seed+10000000),
                                   trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(physical,trace)>10,won)
                    self.assertEqual(tuple(map(len,physical)),
                                     ((8,8,7,7) if players==4 else
                                      (30//players,)*players))
                    for r,(_before,moves,_after) in enumerate(trace):
                        self.assertEqual(
                            tuple(p for p,_v in moves),
                            tuple(p for p,h in enumerate(physical)
                                  if len(h)>r))
                    if mode=="untouched":
                        self.assertEqual(trace[:len(original)],original)

    def test_local_terminal_sensible_on_altered_public_prefix(self):
        for players in (4,5,6):
            seed=896000000+players
            physical=deal(players,Random(seed))
            for mode in ("last","role","scarce","fresh"):
                policy=CoherentCollisionStandard(players,mode)
                won,trace=play(physical,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                self.assertEqual(won,trace[-1][2]>10)
                self.assertTrue(len(trace)>=1)

    def test_invalid_variant_or_mode(self):
        for n,mode in ((3,"role"),(4,"secret"),(7,"untouched")):
            with self.assertRaises(ValueError):
                CoherentCollisionStandard(n,mode)

if __name__=="__main__":
    unittest.main()
