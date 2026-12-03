"""Independent audits of the four-player common-belief two-seat team plan."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from four_exact import FourExact
from free_absence import FreeAbsence
from final_round_reservation import independent_replay
from joint_bayes_four import (JointFour, OneSeatControl, compatible, plan_worlds,
                              public_plan)


def state(seed):
    hands = deal(4, Random(seed))
    _, trace = play(hands, FreeAbsence(4, 1, "all"), trace=True)
    if len(trace) <= 6:
        return None
    public = trace[:6]
    remaining = [list(h) for h in hands]
    for _, plays, _ in public:
        for p, v in plays:
            remaining[p].remove(v)
    return hands, public, remaining


class JointFourTests(unittest.TestCase):
    def test_real_hands_always_compatible_with_public_posterior(self):
        checked = 0
        for seed in range(91600000, 91600060):
            s = state(seed)
            if s is None:
                continue
            _, history, left = s
            actual = tuple(tuple(sorted(h)) for h in left)
            worlds = plan_worlds(history)
            self.assertTrue(any(h0 == actual[0] and h1 == actual[1]
                                for h0, h1, weight, payoff in worlds))
            base = FreeAbsence(4, 1, "all")
            self.assertTrue(all(compatible(base, actual[p], history, p)
                                for p in range(4)))
            self.assertGreater(sum(weight for h0, h1, weight, pay in worlds), 0)
            self.assertLessEqual(sum(weight for h0, h1, weight, pay in worlds), 180)
            checked += 1
        self.assertGreater(checked, 30)

    def test_conditional_public_expectation_nondecreasing(self):
        inspected = 0
        for seed in range(91700000, 91700040):
            s = state(seed)
            if s is None:
                continue
            _, history, left = s
            maps, diagnostic, first_only = public_plan(history)
            initial, final, norm, passes = diagnostic
            self.assertGreaterEqual(final, initial)
            worlds = plan_worlds(history)
            joint_score = sum(
                weight * payoff[2 * h0.index(maps[0][h0])
                                + h1.index(maps[1][h1])]
                for h0, h1, weight, payoff in worlds
            )
            self.assertEqual(joint_score, final)
            base = FreeAbsence(4, 1, "all")
            seat0_score = sum(
                weight * payoff[
                    2 * h0.index(first_only[h0]) +
                    h1.index(base(h1, history[-1][2], history, 1, Random(0)))
                ]
                for h0, h1, weight, payoff in worlds
            )
            self.assertGreaterEqual(final, seat0_score)
            self.assertGreaterEqual(seat0_score, initial)
            inspected += 1
        self.assertGreater(inspected, 20)

    def test_one_seat_control_reproduces_existing_exact_champion(self):
        base = FreeAbsence(4, 1, "all")
        one = OneSeatControl(base)
        old = FourExact(base, 0)
        compared = 0
        for seed in range(91800000, 91800100):
            s = state(seed)
            if s is None:
                continue
            _, history, remaining = s
            if remaining[0][0] == remaining[0][1]:
                continue
            t = history[-1][2]
            self.assertEqual(one(tuple(remaining[0]), t, history, 0, Random(0)),
                             old(tuple(remaining[0]), t, history, 0, Random(0)))
            compared += 1
        self.assertGreater(compared, 30)

    def test_no_hidden_hand_access_and_independent_public_replay(self):
        base = FreeAbsence(4, 1, "all")
        joint = JointFour(base)
        for seed in range(91900000, 91900025):
            hands = deal(4, Random(seed))
            won, history = play(hands, joint, trace=True)
            self.assertEqual(independent_replay(hands, history) > 10, won)
            for before, choices, after in history:
                self.assertEqual(set(p for p, v in choices), set(range(len(choices))))
            if len(history) >= 7:
                for p in (0, 1):
                    self.assertEqual(joint(tuple(hands[p]), 1, (), p, Random(0)),
                                     base(tuple(hands[p]), 1, (), p, Random(0)))


if __name__ == "__main__":
    unittest.main()
