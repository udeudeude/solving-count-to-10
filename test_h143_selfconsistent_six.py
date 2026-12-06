"""Skeptical original-engine support checks for H143 changed SIX policy."""
import unittest
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal,play
from h139_coherent_collision_standard import CoherentCollisionStandard
from h143_selfconsistent_six import (
    MODES,H143TrueOpeningSix,changed_six_plan)
from standard_champions import champion_standard


class H143Skeptic(unittest.TestCase):
    def test_true_six_private_hands_survive_altered_public_likelihood(self):
        for mode in MODES:
            for i in range(12):
                seed=903600000+1000*MODES.index(mode)+i
                physical=deal(6,Random(seed))
                anon=CoherentCollisionStandard(6,mode)
                original_won,trace=play(physical,anon,Random(seed+10000000),
                                        trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,trace)>10,
                                 original_won)
                self.assertEqual(tuple(map(len,physical)),(5,)*6)
                if len(trace)<=3:continue
                public=trace[:3]
                remaining=[list(h) for h in physical]
                for _t,moves,_a in public:
                    for p,v in moves:remaining[p].remove(v)
                self.assertEqual(tuple(map(len,remaining)),(2,)*6)
                for p in range(6):
                    pair=tuple(sorted(remaining[p]))
                    self.assertTrue(prior_play_compatible(
                        anon,pair,public,p),(mode,seed,p,pair))
                tables,mass,stats=changed_six_plan(public,mode,10000,2)
                if tables:
                    worlds,before,after,flips=stats
                    self.assertTrue(0<=before<=after<=mass and worlds>0)
                    for p in range(6):
                        self.assertIn(tuple(sorted(remaining[p])),tables[p])
                challenger=H143TrueOpeningSix(mode,10000,2)
                won,new=play(physical,challenger,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,new)>10,won)
                self.assertEqual(new[:3],public)
                if tables:
                    for p in range(6):
                        pair=tuple(sorted(remaining[p]))
                        self.assertEqual(dict(new[3][1])[p],tables[p][pair])

    def test_reject_invalid_configuration(self):
        with self.assertRaises(ValueError):
            H143TrueOpeningSix("oracle")
        with self.assertRaises(ValueError):
            H143TrueOpeningSix("last",3000)
        with self.assertRaises(ValueError):
            changed_six_plan((),"last")
        with self.assertRaises(ValueError):
            changed_six_plan((),"oracle")

    def test_champion_immutable(self):
        seed=903699888
        physical=deal(6,Random(seed))
        policy=champion_standard(6)
        a=play(physical,policy,Random(seed+10000000))
        b=play(physical,policy,Random(seed+10000000))
        self.assertEqual(a,b)


if __name__=="__main__":
    unittest.main()
