"""Versioned reproducibility and source-engine audit for current STANDARD champions."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import (
    baseline_standard, pre_h97_four, champion_standard, CHAMPION_EVIDENCE)
from dual_late_four import DualLateFour
from private_monopoly_certificate_standard import PrivateMonopolyShield
from frontier_risk_tax_standard import FrontierRiskTax
from public_team_five import PublicTeamFive
from policy_conditioned_posterior import actual_shield


class ChampionRegistryTests(unittest.TestCase):
    def test_exact_named_policies_and_references(self):
        self.assertEqual(set(CHAMPION_EVIDENCE), {4, 5, 6})
        four = champion_standard(4)
        old = baseline_standard(4)
        five = champion_standard(5)
        six = champion_standard(6)
        self.assertIsInstance(old, DualLateFour)
        self.assertEqual(old.first_seat, 1)
        self.assertIsInstance(four, FrontierRiskTax)
        self.assertEqual((four.players, four.gap, four.preference),
                         (4, 1, "obsolete"))
        self.assertIsInstance(four.base, PrivateMonopolyShield)
        self.assertEqual(four.base.players, 4)
        self.assertIsInstance(four.base.reference, DualLateFour)
        self.assertEqual(four.base.reference.first_seat, 1)
        self.assertIsInstance(pre_h97_four(), PrivateMonopolyShield)
        self.assertEqual(five, PublicTeamFive("best", 3, "shield"))
        self.assertEqual(type(six), type(actual_shield(6)))
        for n in (3, 7):
            with self.assertRaises(ValueError):
                champion_standard(n)
            with self.assertRaises(ValueError):
                baseline_standard(n)

    def test_original_source_engine_replay_and_private_boundaries(self):
        for players in (4, 5, 6):
            policy = champion_standard(players)
            for seed in (523500000 + players*1000 + i for i in range(5)):
                hands = deal(players, Random(seed))
                win, history = play(hands, policy, Random(seed+10_000_000),
                                    cards_per_turn=1, trace=True)
                self.assertEqual(win, independent_replay(hands, history)>10,
                                 (players, seed))
                for i, (_before, moves, _after) in enumerate(history):
                    active = tuple(p for p,h in enumerate(hands) if len(h)>i)
                    self.assertEqual(tuple(p for p,_ in moves), active)
                    self.assertEqual(len(moves), len(active))

    def test_independent_four_holdout_rescue_witnesses(self):
        # These seeds were frozen before the paired 8,000-deal confirmation.
        for seed in (526400165, 527400060):
            physical = deal(4, Random(seed))
            old, t_old = play(physical, baseline_standard(4),
                              Random(seed+10_000_000), trace=True)
            new, t_new = play(physical, pre_h97_four(),
                              Random(seed+10_000_000), trace=True)
            self.assertFalse(old, seed)
            self.assertTrue(new, seed)
            self.assertEqual(independent_replay(physical, t_old)>10, old)
            self.assertEqual(independent_replay(physical, t_new)>10, new)

    def test_confirmed_h97_four_rescue_and_regression_witnesses(self):
        # Two previously untouched 4,000-deal cohorts. The empirical
        # improvement is population-level; regression witnesses are real.
        control, promoted = pre_h97_four(), champion_standard(4)
        for seed, expected_control, expected_promoted in (
            (633400047,False,True),
            (634400044,False,True),
            (633400066,True,False),
            (634400143,True,False),
        ):
            hands=deal(4,Random(seed))
            old,old_trace=play(hands,control,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            new,new_trace=play(hands,promoted,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            self.assertEqual((old,new),(expected_control,expected_promoted),seed)
            self.assertEqual(old_trace[:5],new_trace[:5])
            self.assertEqual(independent_replay(hands,old_trace)>10,old)
            self.assertEqual(independent_replay(hands,new_trace)>10,new)


if __name__=="__main__":
    unittest.main()
