"""Skeptical independent checks of yielded-opening public likelihoods.

These tests never use actual opponent hands inside a playing policy.
The auditor knows dealt hands solely to verify compatible hypotheses.
"""
import unittest
from collections import Counter
from math import comb
from random import Random

from exact_belief import (ExactPublicPosterior, candidate_pairs,
                          prior_play_compatible)
from final_round_reservation import independent_replay
from game import deal, play
from joint_six import public_team_plan
from public_meta_team_six import best_public_nomination
from best_fourth_six import public_best_fourth
from rebalanced_six import RebalancedSix
from yield_opening_aware_six import YIELD_REBALANCED, YieldOpeningAwareSix


def yielded_state():
    """Find an actual first-turn sacrifice with a full three-round history."""
    ordinary = RebalancedSix()
    for seed in range(173600000, 173600500):
        dealt = deal(6, Random(seed))
        original = ordinary(tuple(dealt[0]),1,(),0,Random(0))
        altered = YIELD_REBALANCED(tuple(dealt[0]),1,(),0,Random(0))
        if original != 1 or altered != 10:
            continue
        _, history = play(dealt, YIELD_REBALANCED,trace=True,cards_per_turn=1)
        if len(history) < 3 or history[2][2] > 10:
            continue
        used = Counter(v for _,moves,_ in history[:3] for _,v in moves)
        if any(used[v] == 3 for v in range(history[2][2],11)):
            continue
        remaining = [list(hand) for hand in dealt]
        for _, moves, _ in history[:3]:
            for seat, value in moves:
                remaining[seat].remove(value)
        return seed, dealt, history[:3], remaining
    raise AssertionError("could not locate a yielded opening in fixed audit pool")


class YieldOpeningPosteriorTest(unittest.TestCase):

    def test_gate_and_one_card_engine_at_all_primary_counts(self):
        self.assertEqual(
            YIELD_REBALANCED((1,3,4,5,10),1,(),0,Random(0)), 10)
        self.assertEqual(
            RebalancedSix()((1,3,4,5,10),1,(),0,Random(0)), 1)
        for players in (4,5,6):
            for seed in (173400007,173400029,173400071):
                hands = deal(players, Random(seed))
                if players == 6:
                    policy = YIELD_REBALANCED
                else:
                    from target_yield_six import control
                    policy = control(players)
                won, hist = play(hands,policy,cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,hist)>10, won)
                for round_number,(_,moves,_) in enumerate(hist):
                    active = tuple(i for i,hand in enumerate(hands)
                                   if len(hand)>round_number)
                    self.assertEqual(tuple(p for p,_ in moves),active)
                if players == 4:
                    self.assertEqual(sorted(map(len,hands)),[7,7,8,8])

    def test_first_round_sacrifice_alters_posterior_support(self):
        _, dealt, history, remaining = yielded_state()
        self.assertEqual(dict(history[0][1])[0],10)
        self.assertIn(1,remaining[0] + [v for _,moves,_ in history[1:] for p,v in moves if p==0])
        self.assertFalse(prior_play_compatible(
            RebalancedSix(),tuple(sorted(remaining[0])),history,0))
        self.assertTrue(prior_play_compatible(
            YIELD_REBALANCED,tuple(sorted(remaining[0])),history,0))
        for me in range(6):
            own = tuple(sorted(remaining[me]))
            posterior = ExactPublicPosterior(
                YIELD_REBALANCED,own,history,me)
            self.assertGreater(posterior.total,0)
            for i,other in enumerate(posterior.others):
                self.assertIn(tuple(sorted(remaining[other])),
                              posterior.options[i])

    def test_public_world_mass_matches_independent_private_marginalization(self):
        _,_,history,_ = yielded_state()
        target = history[-1][2]
        discarded = Counter(v for _,moves,_ in history for _,v in moves)
        residual = tuple(3-discarded[v] for v in range(1,11))
        if any(residual[v-1] == 0 for v in range(target,11)):
            self.skipTest("opening has no physically winnable continuation")
        seats, actions, values = public_team_plan(
            history,"fixed",YIELD_REBALANCED)
        initial, single, joint, mass, _ = values
        self.assertGreater(mass,0)
        self.assertTrue(initial <= single <= joint <= mass)
        pool = [v for v in range(1,11) for _ in range(residual[v-1])]
        marginal_mass = 0
        for pair in candidate_pairs(pool):
            if not prior_play_compatible(YIELD_REBALANCED,pair,history,seats[0]):
                continue
            try:
                posterior = ExactPublicPosterior(
                    YIELD_REBALANCED,pair,history,seats[0])
            except AssertionError as exc:
                self.assertTrue(
                    "invalid exact posterior support" in str(exc)
                    or "public transcript impossible" in str(exc))
                continue
            a,b=pair
            ways=(comb(residual[a-1],2) if a==b
                  else residual[a-1]*residual[b-1])
            marginal_mass+=ways*posterior.total
        self.assertEqual(mass,marginal_mass)
        _,three_seats,three_actions,diagnostics = best_public_nomination(
            history,base=YIELD_REBALANCED)
        self.assertEqual(diagnostics[1],mass)
        self.assertGreaterEqual(diagnostics[0],joint)
        fourth,choices,four_values=public_best_fourth(
            history,YIELD_REBALANCED)
        self.assertNotIn(fourth,three_seats)
        self.assertEqual(four_values[2],mass)
        self.assertGreaterEqual(four_values[0],four_values[1])
        self.assertGreaterEqual(four_values[0],diagnostics[0])

    def test_responders_share_opening_and_obey_private_information(self):
        hands = deal(6, Random(173600003))
        traces=[]
        for policy in (YIELD_REBALANCED,YieldOpeningAwareSix(2),
                       YieldOpeningAwareSix(3),YieldOpeningAwareSix(4)):
            won,history = play(hands,policy,cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,history)>10,won)
            self.assertTrue(all(len(moves)==6 for _,moves,_ in history))
            traces.append(history[:3])
        self.assertEqual(traces,[traces[0]]*len(traces))
        with self.assertRaises(ValueError):
            YieldOpeningAwareSix(5)


if __name__=="__main__":
    unittest.main()
