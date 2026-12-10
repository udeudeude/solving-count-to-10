"""Independent skeptical checks for H370 public rank extinction."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from h370_public_extinction_clock import public_deaths, audit, ROUNDS

class H370Tests(unittest.TestCase):
    def test_triple_future_consumption(self):
        event = public_deaths(((1, ((0, 8), (1, 8), (2, 8), (3, 1)), 2),))
        self.assertEqual(len(event), 1)
        self.assertEqual((event[0]["rank"], event[0]["previously_public"],
                          event[0]["played_in_fatal_round"], event[0]["kind"]),
                         (8, 0, 3, "premature_future"))

    def test_unique_singleton_can_destroy_a_future_rank(self):
        history = ((1, ((0, 8), (1, 8), (2, 2), (3, 3)), 1),
                   (1, ((0, 8), (1, 4), (2, 5), (3, 6)), 1))
        event = public_deaths(history)
        self.assertEqual([(e["rank"], e["round"], e["played_in_fatal_round"],
                           e["kind"]) for e in event],
                         [(8, 2, 1, "premature_future")])

    def test_current_rank_collision_and_obsolete_discard(self):
        event = public_deaths(((1, ((0, 1), (1, 1), (2, 1), (3, 4)), 1),))
        self.assertEqual((event[0]["rank"], event[0]["kind"],
                          event[0]["played_in_fatal_round"]),
                         (1, "current_target_collision", 3))
        obsolete = ((1, ((0, 1), (1, 2), (2, 3), (3, 4)), 5),
                    (5, ((0, 1), (1, 1), (2, 5), (3, 6)), 7),
                    (7, ((0, 7), (1, 8), (2, 9), (3, 10)), 11))
        self.assertEqual(public_deaths(obsolete), [])

    def test_legal_round_limits_and_deck(self):
        for n in (4,5,6):
            hand = deal(n, Random(37000+n))
            self.assertEqual(Counter(x for h in hand for x in h),
                             Counter({r:3 for r in range(1,11)}))
            self.assertEqual(sorted(map(len,hand)),
                             [7,7,8,8] if n == 4 else [30//n]*n)
            won, history = play(hand,
                lambda h,t,history,seat,rng: min(h), trace=True,
                cards_per_turn=1)
            self.assertLessEqual(len(history),ROUNDS[n])
            if won:
                self.assertFalse(public_deaths(history))

    def test_only_frozen_cohorts(self):
        with self.assertRaises(AssertionError):
            audit(3,0,100)
        with self.assertRaises(AssertionError):
            audit(4,42,100)
        with self.assertRaises(AssertionError):
            audit(6,0,99)

if __name__ == "__main__":
    unittest.main()
