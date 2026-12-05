"""Independent skeptical tests for public-belief all-five-seat team optimization."""
from collections import Counter
from math import comb
from random import Random
import unittest

from exact_belief import candidate_pairs,prior_play_compatible
from final_round_reservation import independent_replay
from game import deal,play
from policy_conditioned_posterior import (
    PolicyConditionedPosterior,ConditionedFifth,actual_shield)
from public_team_five import PublicTeamFive,public_team_plan_five


def sample_state():
    base=actual_shield(5)
    for seed in range(506501000,506501100):
        physical=deal(5,Random(seed))
        won,trace=play(physical,base,Random(seed+10000000),
                       trace=True,cards_per_turn=1)
        if len(trace)<=4:continue
        prefix=trace[:4]
        shown=Counter(v for _,moves,_ in prefix for _,v in moves)
        target=prefix[-1][2]
        if any(shown[v]==3 for v in range(target,11)):
            continue
        remaining=[list(hand) for hand in physical]
        for _before,moves,_after in prefix:
            for seat,value in moves:remaining[seat].remove(value)
        if all(len(hand)==2 for hand in remaining):
            return physical,prefix,remaining,seed
    raise AssertionError("no usable physical endgame state")


class PublicTeamFiveTests(unittest.TestCase):
    def test_public_information_and_monotone_exact_expectation(self):
        physical,h,remaining,seed=sample_state()
        reference=actual_shield(5)
        for p,pair in enumerate(remaining):
            self.assertTrue(prior_play_compatible(reference,
                tuple(sorted(pair)),h,p),(seed,p))
        for order in ("forward","reverse"):
            table,mass,(before,after),flips=public_team_plan_five(h,order,2)
            self.assertEqual(len(table),5)
            self.assertGreater(mass,0)
            self.assertLessEqual(mass,113400)
            self.assertGreaterEqual(after,before)
            for seat,pair in enumerate(remaining):
                self.assertIn(tuple(sorted(pair)),table[seat])
                self.assertIn(table[seat][tuple(sorted(pair))],pair)
            self.assertGreaterEqual(flips,0)
            _,m1,(_a,score1),_=public_team_plan_five(h,order,1)
            self.assertEqual(m1,mass)
            self.assertGreaterEqual(after,score1)

    def test_public_best_order_conditioned_start_is_exactly_noninferior(self):
        physical,h,remaining,_seed=sample_state()
        forward=public_team_plan_five(h,"forward",3,"conditioned")
        reverse=public_team_plan_five(h,"reverse",3,"conditioned")
        chosen=public_team_plan_five(h,"best",3,"conditioned")
        self.assertEqual(chosen[1],forward[1])
        self.assertEqual(chosen[1],reverse[1])
        self.assertEqual(chosen[2][0],forward[2][0])
        self.assertEqual(chosen[2][0],reverse[2][0])
        self.assertGreaterEqual(chosen[2][1],forward[2][1])
        self.assertGreaterEqual(chosen[2][1],reverse[2][1])
        self.assertGreaterEqual(chosen[2][1],chosen[2][0])
        shorter=public_team_plan_five(h,"best",2,"conditioned")
        self.assertGreaterEqual(chosen[2][1],shorter[2][1])
        self.assertIn(chosen[0][0][tuple(sorted(remaining[0]))],
                      remaining[0])

    def test_original_game_replay_frozen_prefix_and_private_legality(self):
        reference=actual_shield(5)
        for seed in (506501002,506501003,506501005,506501009):
            physical=deal(5,Random(seed))
            results={}
            for name,policy in (
                 ("shield",reference),
                 ("conditioned",ConditionedFifth(reference)),
                 ("forward",PublicTeamFive("forward",2)),
                 ("reverse",PublicTeamFive("reverse",2))):
                won,h=play(physical,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(physical,h)>10,
                                 (seed,name))
                self.assertTrue(all(tuple(p for p,_ in moves)==tuple(range(5))
                                    for _,moves,_ in h))
                results[name]=won,h
            first=results["shield"][1][:4]
            self.assertTrue(all(x[1][:4]==first for x in results.values()))
        with self.assertRaises(ValueError):
            PublicTeamFive("invented",2)
        with self.assertRaises(ValueError):
            PublicTeamFive("forward",5)
        with self.assertRaises(ValueError):
            public_team_plan_five((),"forward",2)

    def test_independent_mass_normalization_from_focal_posteriors(self):
        """Sum a different conditional dynamic program over physical own pairs."""
        physical,h,remaining,_seed=sample_state()
        shown=Counter(v for _,moves,_ in h for _,v in moves)
        surviving=[3-shown[v] for v in range(1,11)]
        pool=[v for v in range(1,11) for _ in range(surviving[v-1])]
        reference=actual_shield(5)
        focal=0
        weighted_total=0
        for pair in candidate_pairs(pool):
            if not prior_play_compatible(reference,pair,h,focal):
                continue
            c=Counter(pair)
            ways=(comb(surviving[pair[0]-1],2) if pair[0]==pair[1]
                  else surviving[pair[0]-1]*surviving[pair[1]-1])
            try:
                model=PolicyConditionedPosterior(5,reference,pair,h,focal)
            except AssertionError as exc:
                if "actual policy makes observed transcript impossible" in str(exc):
                    continue
                raise
            weighted_total+=ways*model.total
        _,mass,_,_=public_team_plan_five(h,"forward",2)
        self.assertEqual(weighted_total,mass)


if __name__=="__main__":
    unittest.main()
