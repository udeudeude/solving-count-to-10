"""Independent skeptical and legal-information tests for a third six-player seat."""
from collections import Counter
from random import Random
import unittest

from exact_expectation import exact_action_scores
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from game import deal, play
from joint_six import JointSix, nominated_seats
from third_six import ThirdSix, third_scores, third_seat


class ThirdSixTests(unittest.TestCase):
    def test_public_seats_distinct(self):
        for target in range(1, 11):
            a, b = nominated_seats(target)
            c = third_seat(target)
            self.assertEqual(len({a,b,c}),3)
            self.assertEqual(c,(a+2)%6)

    def test_wrong_opening_rejected(self):
        with self.assertRaises(ValueError):
            ThirdSix(BookSix(horizon=1))

    def test_same_first_three_rounds(self):
        base = BookSix()
        new = ThirdSix()
        for seed in range(87099000,87099030):
            hands = deal(6, Random(seed))
            _, trace = play(hands, base, trace=True)
            left = [list(h) for h in hands]
            for r, (target, moves, _) in enumerate(trace[:3]):
                for p in range(6):
                    self.assertEqual(new(tuple(left[p]),target,trace[:r],p,Random(7)),
                                     base(tuple(left[p]),target,trace[:r],p,Random(8)))
                for p,v in moves:
                    left[p].remove(v)

    def test_score_parity_with_independent_exact_solver(self):
        checked = 0
        for seed in range(87099100,87099200):
            hands=deal(6,Random(seed))
            _, trace=play(hands,BookSix(),trace=True)
            if len(trace)<4:
                continue
            prefix=trace[:3]
            target=prefix[-1][2]
            p=third_seat(target)
            left=list(hands[p])
            for _, moves, _ in prefix:
                for seat, value in moves:
                    if seat==p:
                        left.remove(value)
            if left[0] == left[1]:
                continue
            self.assertEqual(third_scores(tuple(left),target,prefix,p,
                                          coordinated=False),
                             exact_action_scores(BookSix(),tuple(left),
                                                 target,prefix,p))
            checked += 1
            if checked == 5:
                break
        self.assertEqual(checked,5)

    def test_conditional_expectation_never_decreases(self):
        checked = changes = 0
        for seed in range(87099300,87099390):
            hands=deal(6,Random(seed))
            _, trace=play(hands,BookSix(),trace=True)
            if len(trace)<4:
                continue
            prefix=trace[:3]
            target=prefix[-1][2]
            p=third_seat(target)
            left=list(hands[p])
            for _, moves, _ in prefix:
                for seat,value in moves:
                    if seat==p:
                        left.remove(value)
            if left[0] == left[1]:
                continue
            old=JointSix()(tuple(left),target,prefix,p,Random(0))
            candidate=ThirdSix()(tuple(left),target,prefix,p,Random(99))
            s0,s1,n=third_scores(tuple(left),target,prefix,p)
            self.assertGreater(n,0)
            scores={left[0]:s0,left[1]:s1}
            self.assertGreaterEqual(scores[candidate],scores[old])
            changes+=int(candidate!=old)
            checked+=1
            if checked==10:
                break
        self.assertEqual(checked,10)
        print("THIRD_SIX_LOCAL_CHANGES",changes, "of",checked,flush=True)

    def test_no_hidden_hand_access_and_replay(self):
        base = JointSix()
        newer = ThirdSix()
        for seed in range(87099500,87099550):
            hands=deal(6,Random(seed))
            results=[]
            for policy in (base,newer):
                won, trace=play(hands,policy,Random(seed+10000000),
                                trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                for _,moves,_ in trace:
                    self.assertEqual(len(moves),6)
                    self.assertEqual(len(set(p for p,v in moves)),6)
                results.append(won)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))

    def test_private_information_decision_is_rng_independent(self):
        checked = 0
        for seed in range(87099700,87099740):
            hands=deal(6,Random(seed))
            _, history=play(hands,BookSix(),trace=True)
            if len(history)<4:
                continue
            prefix=history[:3]
            p=third_seat(prefix[-1][2])
            left=list(hands[p])
            for _, moves, _ in prefix:
                for seat, value in moves:
                    if seat==p:
                        left.remove(value)
            policy=ThirdSix()
            self.assertEqual(policy(tuple(left),prefix[-1][2],prefix,p,Random(7)),
                             policy(tuple(left),prefix[-1][2],prefix,p,Random(987)))
            checked+=1
            if checked==6:
                break
        self.assertEqual(checked,6)


    def test_frozen_holdout_rescues_and_regressions(self):
        # These seeds were identified only AFTER both disjoint frozen 10k
        # cohorts completed; never use them as strategy tuning seeds.
        joint, third = JointSix(), ThirdSix()
        for seed, expectation in (
            (87100007, (False, True)),
            (87100070, (True, False)),
            (87200048, (False, True)),
            (87200074, (True, False)),
        ):
            hands = deal(6, Random(seed))
            actual = (
                play(hands, joint, cards_per_turn=1),
                play(hands, third, cards_per_turn=1),
            )
            self.assertEqual(actual, expectation)


if __name__=="__main__":
    unittest.main()
