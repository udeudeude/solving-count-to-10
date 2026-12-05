"""Skeptical tests for cross-seed exact common-posterior coordination."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import actual_shield
from public_team_five import public_team_plan_five
from public_seed_ensemble_five import (public_seed_ensemble_plan_five,
                                       PublicSeedEnsembleFive,cohort)


class PublicSeedEnsembleTests(unittest.TestCase):
    def test_public_dominance_and_actual_pair_support(self):
        reference=actual_shield(5)
        eligible=0
        strict=0
        for seed in range(519500000,519500050):
            physical=deal(5,Random(seed))
            _win,trace=play(physical,reference,Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
            if len(trace)<=4:
                continue
            history=trace[:4]
            chosen,mass,score,label,adv=public_seed_ensemble_plan_five(history)
            shield=public_team_plan_five(history,"best",3,"shield")
            conditioned=public_team_plan_five(history,"best",3,"conditioned")
            self.assertEqual(shield[1],conditioned[1])
            self.assertEqual(mass,shield[1])
            self.assertGreaterEqual(score,shield[2][1])
            self.assertGreaterEqual(score,conditioned[2][1])
            self.assertEqual(adv,max(0,conditioned[2][1]-shield[2][1]))
            if not chosen:
                self.assertEqual((mass,score,label,adv),(0,0,"abstain",0))
                continue
            eligible+=1
            strict+=int(adv>0)
            remaining=[list(h) for h in physical]
            for _t,moves,_a in history:
                for player,value in moves:remaining[player].remove(value)
            for player,hand in enumerate(remaining):
                pair=tuple(sorted(hand))
                self.assertIn(pair,chosen[player])
                self.assertIn(chosen[player][pair],hand)
            self.assertEqual(public_seed_ensemble_plan_five(history),
                             (chosen,mass,score,label,adv))
        self.assertGreater(eligible,0)
    def test_source_replay_and_no_change_before_fourth(self):
        base=actual_shield(5)
        candidate=PublicSeedEnsembleFive()
        for seed in range(519500060,519500067):
            hands=deal(5,Random(seed))
            old,a=play(hands,base,Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
            new,b=play(hands,candidate,Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
            self.assertEqual(a[:4],b[:4])
            self.assertEqual(old,independent_replay(hands,a)>10)
            self.assertEqual(new,independent_replay(hands,b)>10)
    def test_paired_cohort_smoke(self):
        old,new,conditioned,counts=cohort(519500080,14,audit=14)
        self.assertEqual((len(old),len(new),len(conditioned)),(14,14,14))
        self.assertLessEqual(counts["positive_advantage_prefixes"],
                             counts["reached_endgame"])


if __name__=="__main__":
    unittest.main()
