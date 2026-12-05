"""H124 FIVE true posterior and incumbent-anchored common team tests."""
import unittest
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal,play
from h124_correct_five import CorrectedChampionFive,corrected_public_team_five,cohort
from policy_conditioned_posterior import actual_shield
from public_team_five import public_team_plan_five
from standard_champions import champion_standard


class H124FiveTests(unittest.TestCase):
    def test_bad_configuration(self):
        with self.assertRaises(ValueError):
            corrected_public_team_five((),2)
        with self.assertRaises(ValueError):
            CorrectedChampionFive(4)
        with self.assertRaises(ValueError):
            corrected_public_team_five((),4)
    def test_source_and_no_early_change(self):
        for seed in range(996500000,996500009):
            physical=deal(5,Random(seed))
            traces=[]
            for policy in (champion_standard(5),
                           CorrectedChampionFive(1),
                           CorrectedChampionFive(2)):
                win,trace=play(physical,policy,Random(seed+10_000_000),
                               cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(physical,trace)>10,win)
                traces.append(trace)
            self.assertEqual(traces[0][:4],traces[1][:4])
            self.assertEqual(traces[0][:4],traces[2][:4])
    def test_corrected_exact_vs_legacy_initial_policies(self):
        checked=0
        for seed in range(996500100,996500140):
            physical=deal(5,Random(seed))
            won,trace=play(physical,champion_standard(5),
                           Random(seed+10_000_000),trace=True,cards_per_turn=1)
            if len(trace)<=4:continue
            prefix=trace[:4]
            original,mass,score,flips=public_team_plan_five(
                prefix,"best",3,"shield")
            corrected,physical_mass,detail=corrected_public_team_five(prefix,2)
            if not original:continue
            checked+=1
            self.assertGreater(physical_mass,0)
            self.assertGreaterEqual(detail[1],detail[0])
            left=[list(h) for h in physical]
            for _t,moves,_after in prefix:
                for p,v in moves:left[p].remove(v)
            for p,h in enumerate(left):
                pair=tuple(sorted(h))
                self.assertTrue(prior_play_compatible(
                    actual_shield(5),pair,prefix,p))
                self.assertIn(pair,original[p])
                self.assertIn(pair,corrected[p])
                self.assertIn(corrected[p][pair],pair)
        self.assertGreater(checked,0)
    def test_fresh_smoke_cohort(self):
        outcomes=cohort(997500100,2,audit=2)
        self.assertEqual(len(outcomes),3)
        self.assertTrue(all(len(v)==2 for v in outcomes.values()))


if __name__=="__main__":
    unittest.main()
