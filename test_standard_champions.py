"""Versioned reproducibility and source-engine audit for current STANDARD champions."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import (
    baseline_standard, pre_h97_four, pre_h110_four, pre_h129_four, pre_h116_six, pre_h126_six, pre_h127_five, pre_h141_five, pre_h154_four, pre_h156_five, pre_h160_standard, pre_h191_standard,
    champion_standard, pre_h218_five, pre_h222_four, pre_h395_four, pre_h408_five, CHAMPION_EVIDENCE)
from dual_late_four import DualLateFour
from private_monopoly_certificate_standard import PrivateMonopolyShield
from frontier_risk_tax_standard import FrontierRiskTax
from anonymous_terminal_standard import AnonymousTerminal
from public_team_five import PublicTeamFive
from policy_conditioned_posterior import actual_shield
from h122_physical_posterior_six import CorrectedTeamSix
from h124_correct_five import CorrectedChampionFive
from h141_selfconsistent_five import H141TrueOpeningFive
from h128_four_true_prior import CorrectedFourTeam
from h154_reserve_four import H154ReserveFour
from h156_reserve_five import H156ReserveFive
from h189_count_four import H189CountFour
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h384_early_slot_coherent_four import H384CoherentFour
from h188_count_five import H188CountFive
from h216_five_portfolio import H216FivePortfolio
from h398_five_shadow_insurance import H398ShadowFive
from h196_bidirectional_six import H196BidirectionalSix


class ChampionRegistryTests(unittest.TestCase):
    def test_exact_named_policies_and_references(self):
        self.assertEqual(set(CHAMPION_EVIDENCE), {4, 5, 6})
        four = champion_standard(4)
        old = baseline_standard(4)
        h110 = pre_h129_four()
        five = champion_standard(5)
        six = champion_standard(6)
        self.assertIsInstance(old, DualLateFour)
        self.assertEqual(old.first_seat, 1)
        self.assertEqual(pre_h154_four(), CorrectedFourTeam(2, "initial"))
        self.assertEqual(four, H384CoherentFour('bayes'))
        self.assertEqual(pre_h395_four(), H262CoherentFour())
        self.assertIsInstance(H220CoherentFour(),H220CoherentFour)  # explicit historical control intact
        self.assertEqual(pre_h222_four(),H189CountFour("count_rotate_certificate",2))
        self.assertIn("H384",CHAMPION_EVIDENCE[4][0])
        self.assertIn("H263",CHAMPION_EVIDENCE[4][0])
        self.assertEqual(pre_h191_standard(4), H154ReserveFour("reserve_triple_near", 2))
        self.assertIsInstance(h110, AnonymousTerminal)
        self.assertEqual((h110.players, h110.seat_mode, h110.threshold_percent,
                          h110.zero_only), (4, "all", 0, True))
        self.assertIsInstance(h110.reference, FrontierRiskTax)
        self.assertEqual((h110.reference.players, h110.reference.gap,
                          h110.reference.preference), (4, 1, "obsolete"))
        self.assertIsInstance(h110.reference.base, PrivateMonopolyShield)
        self.assertEqual(h110.reference.base.players, 4)
        self.assertIsInstance(h110.reference.base.reference, DualLateFour)
        self.assertEqual(h110.reference.base.reference.first_seat, 1)
        self.assertEqual(pre_h110_four(), h110.reference)
        self.assertIsInstance(pre_h97_four(), PrivateMonopolyShield)
        self.assertEqual(pre_h127_five(), PublicTeamFive("best", 3, "shield"))
        self.assertEqual(pre_h141_five(), CorrectedChampionFive(2))
        self.assertEqual(pre_h156_five(), H141TrueOpeningFive("last",5000,2))
        self.assertIsInstance(five, H398ShadowFive)
        self.assertEqual(pre_h408_five(),H216FivePortfolio())
        self.assertEqual(pre_h218_five(), H188CountFive("count_rotate_certificate",5000,2))
        self.assertIn("H398", CHAMPION_EVIDENCE[5][0])
        self.assertIn("H216", CHAMPION_EVIDENCE[5][0])
        self.assertEqual(pre_h191_standard(5), H156ReserveFive("reserve_pair_crowded",5000,2))
        self.assertEqual(six, H196BidirectionalSix())
        self.assertEqual(pre_h191_standard(6), CorrectedTeamSix(10000, False, 2))
        self.assertIn('H196', CHAMPION_EVIDENCE[6][0])
        self.assertEqual(pre_h160_standard(4),pre_h154_four())
        self.assertEqual(pre_h160_standard(5),pre_h156_five())
        self.assertEqual(pre_h160_standard(6),CorrectedTeamSix(10000,False,2))
        old_six = pre_h126_six()
        self.assertIsInstance(old_six, AnonymousTerminal)
        self.assertEqual((old_six.players, old_six.seat_mode,
                          old_six.threshold_percent, old_six.zero_only),
                         (6, "all", 0, True))
        self.assertEqual(type(old_six.reference), type(actual_shield(6)))
        self.assertEqual(type(pre_h116_six()), type(actual_shield(6)))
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

    def test_historical_h97_witnesses_replayed_under_true_seven_rows(self):
        # Historical H97 win flags came from an invalid eighth-round model;
        # keep its frozen seeds but test only authentic seven-round physics.
        control, promoted = pre_h97_four(), pre_h110_four()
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
            # Old expected flags are intentionally NOT asserted: after the
            # user's seven-round correction some former rescue witnesses lose.
            self.assertLessEqual(len(old_trace),7)
            self.assertLessEqual(len(new_trace),7)
            self.assertEqual(old_trace[:5],new_trace[:5])
            self.assertEqual(independent_replay(hands,old_trace)>10,old)
            self.assertEqual(independent_replay(hands,new_trace)>10,new)


    def test_confirmed_h110_four_new_rescues_and_pointwise_certificate(self):
        # Independent frozen physical holdouts, not the development seeds.
        from anonymous_terminal_standard import anonymous_scores
        from zero_certificate_standard import physical_fixed_action_impossible
        control, promoted = pre_h110_four(), pre_h129_four()
        for seed in (921401204, 922400401):
            physical = deal(4, Random(seed))
            old,old_trace = play(physical, control, Random(seed+10_000_000),
                                  cards_per_turn=1, trace=True)
            new,new_trace = play(physical, promoted, Random(seed+10_000_000),
                                  cards_per_turn=1, trace=True)
            self.assertFalse(old,seed)
            self.assertTrue(new,seed)
            self.assertEqual(old_trace[:6],new_trace[:6])
            self.assertEqual(independent_replay(physical,new_trace)>10,new)
            residual = [list(h) for h in physical]
            for _t,moves,_a in old_trace[:6]:
                for p,v in moves:
                    residual[p].remove(v)
            old_actions=dict(old_trace[6][1]);new_actions=dict(new_trace[6][1])
            changes=0
            for p,value in old_actions.items():
                if new_actions[p]==value:
                    continue
                score,norm=anonymous_scores(4,tuple(sorted(residual[p])),
                                              old_trace[6][0],old_trace[:6])
                self.assertEqual(dict(score)[value],0)
                self.assertTrue(physical_fixed_action_impossible(
                    physical, old_trace[:6], p, value))
                changes+=1
            self.assertGreater(changes,0)

    def test_h116_independent_six_holdout_rescues_and_physical_certificates(self):
        """Frozen H116 seeds from disjoint 6,000-deal source-verified cohorts."""
        from anonymous_terminal_standard import anonymous_scores
        from zero_certificate_standard import physical_fixed_action_impossible
        control, guarded = pre_h116_six(), pre_h126_six()
        for seed in (955600794, 956602669):
            physical = deal(6, Random(seed))
            old, old_trace = play(physical, control, Random(seed+10_000_000),
                                  cards_per_turn=1, trace=True)
            new, new_trace = play(physical, guarded, Random(seed+10_000_000),
                                  cards_per_turn=1, trace=True)
            self.assertEqual((old,new), (False,True), seed)
            self.assertEqual(old_trace[:3], new_trace[:3])
            self.assertEqual(independent_replay(physical, old_trace)>10, old)
            self.assertEqual(independent_replay(physical, new_trace)>10, new)
            left = [list(h) for h in physical]
            for _before, moves, _after in old_trace[:3]:
                for p,v in moves: left[p].remove(v)
            before, baseline_moves, _after = old_trace[3]
            filtered_moves = dict(new_trace[3][1])
            nchanges = 0
            for p,rank in baseline_moves:
                if filtered_moves[p] == rank: continue
                scores, _denom = anonymous_scores(
                    6, tuple(sorted(left[p])), before, old_trace[:3])
                self.assertEqual(dict(scores)[rank], 0)
                self.assertGreater(dict(scores)[filtered_moves[p]], 0)
                self.assertTrue(physical_fixed_action_impossible(
                    physical, old_trace[:3], p, rank))
                nchanges += 1
            self.assertGreater(nchanges, 0)


    def test_h142_independent_five_rescue_regression_witnesses(self):
        """Preserve frozen H127 and independently verified H141 replacement."""
        for seed, expected_old, expected_new in (
            (901500000, False, True),
            (901500008, True, False),
            (902500002, False, True),
            (902500006, True, False),
        ):
            physical=deal(5,Random(seed))
            for policy,expected in ((pre_h141_five(),expected_old),
                                    (pre_h156_five(),expected_new)):
                won,history=play(physical,policy,Random(seed+10_000_000),
                                 cards_per_turn=1,trace=True)
                self.assertEqual(won,expected,seed)
                self.assertEqual(independent_replay(physical,history)>10,won)
                self.assertTrue(all(tuple(p for p,_v in moves)==tuple(range(5))
                                    for _t,moves,_a in history))


if __name__=="__main__":
    unittest.main()
