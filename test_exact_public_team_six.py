"""H117 skeptical source legality, exact mass normalization and monotonicity."""
import unittest
from random import Random

from game import deal, play
from exact_public_team_six import ExactPublicTeamSix, exact_public_team_plan_six
from policy_conditioned_posterior import actual_shield
from final_round_reservation import independent_replay


class ExactPublicTeamSixTests(unittest.TestCase):
    def test_bad_modes_and_history(self):
        with self.assertRaises(ValueError):
            ExactPublicTeamSix(7)
        with self.assertRaises(ValueError):
            ExactPublicTeamSix(2000,2,"random")
        with self.assertRaises(ValueError):
            exact_public_team_plan_six((),2000,2)

    def test_full_public_plan_and_original_source(self):
        ref=actual_shield(6)
        for seed in range(945600000,945600005):
            hands=deal(6,Random(seed))
            old,old_trace=play(hands,ref,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,old_trace)>10,old)
            new,new_trace=play(hands,ExactPublicTeamSix(2000,2),
                               Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,new_trace)>10,new)
            self.assertEqual(old_trace[:3],new_trace[:3])
            if len(old_trace)<=3:continue
            history=old_trace[:3]
            tables,mass,stats=exact_public_team_plan_six(history,2000,2)
            if not tables:
                self.assertEqual(mass,0)
                continue
            self.assertGreater(mass,0)
            self.assertGreater(stats[0],0)
            self.assertGreaterEqual(stats[2],stats[1])
            left=[list(h) for h in hands]
            for _t,moves,_after in history:
                for p,v in moves:left[p].remove(v)
            for p in range(6):
                private=tuple(sorted(left[p]))
                self.assertIn(private,tables[p])
                self.assertIn(tables[p][private],private)
