"""Verify exact public-history-conditioned six-player belief inference."""
from collections import Counter
from math import comb
from random import Random
import unittest

from game import deal,play
from exact_belief import (
    champion, candidate_pairs, prior_play_compatible, ExactPublicPosterior,
    ExactBeliefDecision,
)
from bayesian_endgame import cohort
from final_round_reservation import independent_replay


class ExactBeliefTests(unittest.TestCase):
    def test_unconstrained_physical_deal_count(self):
        base = champion()
        hands = deal(6, Random(78500000))
        _, history = play(hands,base,trace=True)
        self.assertGreaterEqual(len(history), 4)
        left = [list(h) for h in hands]
        for _, moves, _ in history[:3]:
            for p,v in moves:
                left[p].remove(v)
        post = ExactPublicPosterior(base, left[0], history[:3], 0)
        self.assertGreater(post.total,0)
        self.assertLessEqual(post.total, 113400)
        self.assertGreaterEqual(post.information_bits,0)

    def test_reconstructed_actual_hands_always_explain_public_choices(self):
        base=champion()
        inspected=0
        for seed in range(24):
            hands=deal(6,Random(78600000+seed))
            _,trace=play(hands,base,trace=True)
            if len(trace)<4:
                continue
            leftover=[list(x) for x in hands]
            for _,moves,_ in trace[:3]:
                for p,v in moves:
                    leftover[p].remove(v)
            for q in range(6):
                self.assertTrue(prior_play_compatible(base, leftover[q],
                                                      trace[:3],q))
                posterior=ExactPublicPosterior(base,leftover[q],trace[:3],q)
                self.assertGreater(posterior.total,0)
                for i,p in enumerate(posterior.others):
                    self.assertIn(tuple(sorted(leftover[p])),posterior.options[i])
                inspected+=1
        self.assertGreater(inspected,60)

    def test_posterior_sample_support_and_counts(self):
        base=champion()
        hands=deal(6,Random(78700000))
        _,history=play(hands,base,trace=True)
        self.assertGreaterEqual(len(history),4)
        left=[list(x) for x in hands]
        for _,moves,_ in history[:3]:
            for p,v in moves:
                left[p].remove(v)
        post=ExactPublicPosterior(base,left[1],history[:3],1)
        for seed in range(50):
            sampled=post.draw(Random(seed))
            self.assertEqual(Counter(v for h in sampled.values() for v in h),
                             Counter(post.pool))
            for i,p in enumerate(post.others):
                self.assertIn(tuple(sorted(sampled[p])),post.options[i])

    def test_baseline_preserved_before_final_two_rounds(self):
        base=champion()
        policy=ExactBeliefDecision(base,"all",4,"win")
        for seed in range(5):
            hands=deal(6,Random(78800000+seed))
            won,hist=play(hands,policy,trace=True)
            self.assertEqual(independent_replay(hands,hist)>10,won)
            for r in range(min(3,len(hist))):
                remaining=[list(h) for h in hands]
                for _,moves,_ in hist[:r]:
                    for p,v in moves: remaining[p].remove(v)
                for p in range(6):
                    self.assertEqual(policy(tuple(remaining[p]),hist[r][0],
                                            hist[:r],p,Random(1)),
                                     base(tuple(remaining[p]),hist[r][0],
                                          hist[:r],p,Random(1)))

    def test_exact_posterior_decision_stable_replay(self):
        base=champion()
        strategies={
            "old":base,
            "exact":ExactBeliefDecision(base,"zero",5,"win")
        }
        observed=cohort(78900000,10,strategies,audit=10)
        repeated=cohort(78900000,10,strategies,audit=0)
        self.assertEqual(observed,repeated)


if __name__=="__main__":
    unittest.main()
