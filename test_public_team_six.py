"""Skeptical, source-engine tests for sampled SIX public team planning."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import actual_shield
from public_team_six import SampledPublicTeamSix,public_team_plan_six


def usable_state():
    reference=actual_shield(6)
    for seed in range(513600000,513600150):
        physical=deal(6,Random(seed))
        _won,trace=play(physical,reference,Random(seed+10000000),
                        trace=True,cards_per_turn=1)
        if len(trace)<4:continue
        prefix=tuple(trace[:3])
        shown=Counter(v for _t,moves,_n in prefix for _p,v in moves)
        if all(shown[v]<3 for v in range(prefix[-1][2],11)):
            return physical,prefix,seed
    raise AssertionError("no reachable six-player planner state")


class SampledPublicTeamSixTests(unittest.TestCase):
    def test_public_exact_mass_private_hand_support_and_deterministic_plan(self):
        physical,history,seed=usable_state()
        opts,mass,stats=public_team_plan_six(history,96,256,1,4)
        self.assertEqual(len(opts),6)
        self.assertTrue(0<mass<=7484400)
        self.assertEqual(len(stats),4)
        self.assertEqual(public_team_plan_six(history,96,256,1,4),
                         (opts,mass,stats))
        self.assertEqual(stats[3], bool(stats[2] and stats[1]>=stats[0]+4))
        remaining=[list(hand) for hand in physical]
        for _t,moves,_after in history:
            for player,value in moves:remaining[player].remove(value)
        for p,private in enumerate(remaining):
            pair=tuple(sorted(private))
            self.assertIn(pair,opts[p],(seed,p))
            self.assertIn(opts[p][pair],private,(seed,p))
        with self.assertRaises(ValueError):
            public_team_plan_six(history,123,512,2,8)
        with self.assertRaises(ValueError):
            public_team_plan_six(history,96,256,5,8)

    def test_source_game_and_unchanged_openings(self):
        champion=actual_shield(6)
        new=SampledPublicTeamSix(96,256,1,4)
        for seed in range(513600160,513600166):
            physical=deal(6,Random(seed))
            a,old_trace=play(physical,champion,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            b,new_trace=play(physical,new,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            self.assertEqual(old_trace[:3],new_trace[:3])
            self.assertEqual(a,independent_replay(physical,old_trace)>10)
            self.assertEqual(b,independent_replay(physical,new_trace)>10)
            self.assertTrue(all(tuple(p for p,_ in moves)==tuple(range(6))
                                for _t,moves,_after in new_trace))


if __name__=="__main__":
    unittest.main()
