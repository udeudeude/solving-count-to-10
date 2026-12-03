"""Fixed independently reproducible six-player private-information obstruction.

Two distinct valid full 30-card deals share the SAME first three PUBLIC
rounds and seat zero's last two cards, but require opposite fourth-round
choices if the other players follow the frozen champion.
"""
from collections import Counter
import unittest

from ambiguity_witness import verified_outcome
from exact_belief import champion, ExactPublicPosterior
from game import play


PUBLIC = (
    (1, ((0,1),(1,2),(2,3),(3,4),(4,4),(5,2)), 2),
    (2, ((0,3),(1,1),(2,8),(3,2),(4,10),(5,5)), 4),
    (4, ((0,5),(1,3),(2,7),(3,4),(4,6),(5,8)), 9),
)
ONLY_TEN = [
    [1,3,5,7,10], [2,1,3,9,9], [3,8,7,5,6],
    [4,2,4,1,10], [4,10,6,6,7], [2,5,8,8,9],
]
ONLY_SEVEN = [
    [1,3,5,7,10], [2,1,3,5,9], [3,8,7,6,6],
    [4,2,4,1,9], [4,10,6,7,10], [2,5,8,8,9],
]


class AmbiguityWitnessTests(unittest.TestCase):
    def test_full_deck_conservation_and_indistinguishable_observations(self):
        for hands in (ONLY_TEN, ONLY_SEVEN):
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({v:3 for v in range(1,11)}))
            self.assertEqual(sorted(hands[0][3:]), [7,10])
            _, trace = play(hands, champion(), trace=True)
            self.assertEqual(tuple(trace[:3]), PUBLIC)

    def test_decisions_have_opposite_win_requirements(self):
        base=champion()
        self.assertFalse(verified_outcome(ONLY_TEN,7,base,PUBLIC))
        self.assertTrue(verified_outcome(ONLY_TEN,10,base,PUBLIC))
        self.assertTrue(verified_outcome(ONLY_SEVEN,7,base,PUBLIC))
        self.assertFalse(verified_outcome(ONLY_SEVEN,10,base,PUBLIC))

    def test_both_worlds_are_valid_exact_public_posterior_support(self):
        base=champion()
        prior = [[v for _,moves,_ in PUBLIC for p,v in moves if p==seat]
                 for seat in range(6)]
        post=ExactPublicPosterior(base,(7,10),PUBLIC,0)
        self.assertEqual(post.total, 1152)
        for hands in (ONLY_TEN,ONLY_SEVEN):
            for i,p in enumerate(post.others):
                rest=tuple(sorted([v for v in hands[p] if v not in ()][3:]))
                # Hand order was constructed with the 3 public plays first.
                rest=tuple(sorted(hands[p][3:]))
                self.assertIn(rest,post.options[i])


if __name__ == "__main__":
    unittest.main()
