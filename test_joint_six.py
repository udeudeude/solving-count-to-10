"""Independent legal-information and exact-utility audits of six-player team plan."""
from collections import Counter
from random import Random
import unittest

from game import deal,play
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from joint_six import JointSix, nominated_seats, public_team_plan, cohort


class JointSixTests(unittest.TestCase):
    def test_wrong_opening_cannot_reuse_book_posterior(self):
        from evolved_codebook import BookSix
        with self.assertRaises(ValueError):
            JointSix(BookSix(horizon=1))

    def test_nominated_seats_are_distinct_and_public(self):
        for target in range(1,11):
            a,b=nominated_seats(target)
            self.assertEqual((a+1)%6,b)
            self.assertNotEqual(a,b)

    def test_all_earlier_actions_identical_to_book(self):
        base=BookSix()
        joint=JointSix(base)
        for seed in range(85999000,85999040):
            hands=deal(6,Random(seed))
            won,hist=play(hands,base,trace=True)
            state=[list(h) for h in hands]
            for r,(target,moves,after) in enumerate(hist[:3]):
                for p in range(6):
                    h=tuple(state[p])
                    self.assertEqual(joint(h,target,hist[:r],p,Random(3)),
                                     base(h,target,hist[:r],p,Random(8)))
                for p,v in moves:
                    state[p].remove(v)

    def test_exact_joint_score_is_monotone_from_single(self):
        tested=0
        for seed in range(85999100,85999220):
            hands=deal(6,Random(seed))
            _,hist=play(hands,BookSix(),trace=True)
            if len(hist)<4:
                continue
            seats,plans,stats=public_team_plan(hist[:3])
            old,single,final,norm,worldtypes=stats
            self.assertGreaterEqual(single,old)
            self.assertGreaterEqual(final,single)
            if plans:
                self.assertEqual(set(plans),set(seats))
                self.assertGreater(norm,0)
                self.assertGreater(worldtypes,0)
                left=[list(h) for h in hands]
                for _,moves,_ in hist[:3]:
                    for p,v in moves:
                        left[p].remove(v)
                for p in seats:
                    pair=tuple(sorted(left[p]))
                    self.assertTrue(prior_play_compatible(
                        BookSix(),pair,hist[:3],p))
                    self.assertIn(pair,plans[p])
                    self.assertIn(plans[p][pair],pair)
                tested+=1
        self.assertGreater(tested,15)

    def test_canonical_engine_and_external_replay(self):
        base=BookSix()
        for seed in range(85999300,85999360):
            hands=deal(6,Random(seed))
            win,trace=play(hands,JointSix(base),trace=True,
                           cards_per_turn=1)
            self.assertEqual(independent_replay(hands,trace)>10,win)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))

    def test_same_public_private_observation_stable(self):
        for seed in range(85999400,85999412):
            hands=deal(6,Random(seed))
            _,hist=play(hands,BookSix(),trace=True)
            if len(hist)<4:
                continue
            p=nominated_seats(hist[2][2])[0]
            hand=list(hands[p])
            for _,moves,_ in hist[:3]:
                for player,v in moves:
                    if player==p:
                        hand.remove(v)
            observation=(tuple(hand),hist[2][2],hist[:3],p)
            joint=JointSix(BookSix())
            self.assertEqual(joint(*observation,Random(0)),
                             joint(*observation,Random(99)))

    def test_new_champion_has_real_regressions_against_previous_champion(self):
        from multi_exact_six import IndependentSpecialistsSix
        former = IndependentSpecialistsSix(BookSix(),2,1)
        joint = JointSix(BookSix())
        for seed, expected in (
            (86000082, (False,True)),
            (86000289, (True,False)),
            (86000308, (True,False)),
        ):
            hands=deal(6,Random(seed))
            actual=(play(hands,former,cards_per_turn=1),
                    play(hands,joint,cards_per_turn=1))
            self.assertEqual(actual,expected)

    def test_joint_normalization_matches_independent_marginal_posteriors(self):
        from math import comb
        from exact_belief import candidate_pairs, ExactPublicPosterior
        base = BookSix()
        checked = 0
        for seed in range(85999500,85999575):
            hands=deal(6,Random(seed))
            _,hist=play(hands,base,trace=True)
            if len(hist)<4:
                continue
            prefix=hist[:3]
            seats,plan,stats=public_team_plan(prefix)
            norm=stats[3]
            if not plan:
                continue
            played=Counter(v for _,moves,_ in prefix for _,v in moves)
            residual=Counter({v:3-played[v] for v in range(1,11)})
            pool=[v for v in range(1,11) for _ in range(residual[v])]
            first=seats[0]
            independently_weighted=0
            for a,b in candidate_pairs(pool):
                if not prior_play_compatible(base,(a,b),prefix,first):
                    continue
                ways=(comb(residual[a],2) if a==b else
                      residual[a]*residual[b])
                try:
                    posterior=ExactPublicPosterior(base,(a,b),prefix,first)
                except AssertionError as exc:
                    # A locally compatible candidate may not extend to
                    # any full six-seat physical-card allocation.
                    if "invalid exact posterior support" not in str(exc):
                        raise
                    continue
                independently_weighted+=ways*posterior.total
            self.assertEqual(norm,independently_weighted)
            checked+=1
            if checked==5:
                break
        self.assertEqual(checked,5)

    def test_expected_utility_can_regress_on_an_actual_deal(self):
        from exact_expectation import ExactExpectationDecision
        from multi_exact_six import IndependentSpecialistsSix
        base = BookSix()
        controls = (
            ExactExpectationDecision(base,"target"),
            IndependentSpecialistsSix(base,2,1),
            JointSix(base),
        )
        witness_results = {
            85900029: (True, False, False),
            85900014: (True, False, True),
        }
        for seed, expected in witness_results.items():
            hands=deal(6,Random(seed))
            actual=tuple(play(hands,p,cards_per_turn=1) for p in controls)
            self.assertEqual(actual,expected)

    def test_small_comparison(self):
        out=cohort(85900000,20,audit=20)
        self.assertEqual(set(out),{"single","independent_two","joint_two"})
        self.assertTrue(all(len(x)==20 for x in out.values()))


if __name__=="__main__":
    unittest.main()
