"""Independent legal-boundary and paired-control tests for six-player codebook."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from bayesian_endgame import champion
from exact_expectation import ExactExpectationDecision, exact_action_scores
from evolved_codebook import BookSix
from compare_codebook_exact import compare, paired, strategies


class LearnedBookVersusExactTests(unittest.TestCase):
    def test_frozen_exploratory_cohort_and_scores(self):
        o = compare(81700000, 100, audit=10)
        self.assertEqual({k:sum(v) for k,v in o.items()}, {
            "forward_simple":8, "learned_simple":19,
            "old_exact":11, "learned_exact":22})
        self.assertEqual(paired(o["learned_simple"],o["old_exact"])[:2],
                         (17,9))
        self.assertEqual(paired(o["learned_exact"],o["old_exact"])[:2],
                         (20,9))

    def test_prepenultimate_opening_is_respected(self):
        frozen = strategies()
        for seed in range(81700000,81700020):
            hands=deal(6,Random(seed))
            for label, policy in frozen.items():
                won, transcript = play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(hands,transcript)>10),
                                 won)
                self.assertTrue(all(len(moves)==6
                                    for _,moves,_ in transcript))

    def test_exact_posterior_uses_book_as_prior_action_likelihood(self):
        policy=BookSix()
        for seed in range(81700000,81700010):
            hands=deal(6,Random(seed))
            won, transcript=play(hands,policy,trace=True,cards_per_turn=1)
            if len(transcript)<4: continue
            before,plays,_=transcript[3]
            p=(before-1)%6
            remaining=list(hands[p])
            for _,moves,_ in transcript[:3]:
                remaining.remove(next(v for seat,v in moves if seat==p))
            if len(set(remaining))<2: continue
            hist=tuple(transcript[:3])
            a,b,weight=exact_action_scores(policy,remaining,before,hist,p)
            self.assertGreater(weight,0)
            self.assertTrue(0<=a<=weight and 0<=b<=weight)
            expected=ExactExpectationDecision(policy,"target")(
                tuple(remaining),before,hist,p,Random(1))
            self.assertIn(expected,remaining)

    def test_no_omniscient_hands_enter_policies(self):
        p=BookSix()
        h=(2,3,4,6,8)
        self.assertEqual(p(h,1,(),0,Random(0)),
                         p(h,1,(),0,Random(100)))


if __name__=="__main__":
    unittest.main()
