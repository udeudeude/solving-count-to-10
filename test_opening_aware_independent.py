"""Independent marginalization check for the learned-opening public team.

The joint planner aggregates complete physical worlds by two designated
private pairs. This test independently marginalizes the first seat using
the existing single-agent dynamic program, weighting its pair by the exact
physical combinatorial multiplicity. Equality is not guaranteed by the
joint planner's own assertions and can reveal a wrong prior normalization.
"""
import unittest
from collections import Counter
from math import comb
from random import Random
from game import deal,play
from rebalanced_six import RebalancedSix
from exact_belief import ExactPublicPosterior,candidate_pairs,prior_play_compatible
from exact_expectation import exact_action_scores
from joint_six import public_team_plan


class IndependentOpeningPosteriorTest(unittest.TestCase):
    def test_single_seat_marginal_equals_public_pair_plan(self):
        base=RebalancedSix()
        checked=0
        for seed in range(101083000,101083300):
            hands=deal(6,Random(seed))
            _,full=play(hands,base,trace=True,cards_per_turn=1)
            if len(full)<4:continue
            history=full[:3]
            target=history[-1][2]
            public=Counter(v for _,moves,_ in history for _,v in moves)
            residual=tuple(3-public[v] for v in range(1,11))
            if any(residual[v-1]==0 for v in range(target,11)):
                continue
            seats,_,diag=public_team_plan(history,"fixed",base)
            initial,single,final,mass,_=diag
            weighted_single=weighted_total=0
            pool=[v for v in range(1,11) for _ in range(residual[v-1])]
            for a,b in candidate_pairs(pool):
                pair=(a,b)
                if not prior_play_compatible(base,pair,history,seats[0]):
                    continue
                try:
                    posterior=ExactPublicPosterior(base,pair,history,seats[0])
                except AssertionError as e:
                    if ("invalid exact posterior support" in str(e) or
                        "public transcript impossible" in str(e)):
                        continue
                    raise
                s0,s1,n=exact_action_scores(base,pair,target,history,seats[0])
                self.assertEqual(n,posterior.total)
                ways=comb(residual[a-1],2) if a==b else (
                    residual[a-1]*residual[b-1])
                weighted_total+=ways*n
                weighted_single+=ways*max(s0,s1)
            self.assertEqual(mass,weighted_total)
            self.assertEqual(single,weighted_single)
            self.assertGreaterEqual(final,single)
            self.assertGreaterEqual(single,initial)
            checked+=1
            if checked==2:break
        self.assertEqual(checked,2)

if __name__=="__main__":
    unittest.main()
