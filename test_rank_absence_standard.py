"""Independent skeptical tests for counterfactual ranked-action absence.

The game engine, the action-preference proof, and physical-card auditor
are kept separate. No private opponent hands enter RankedAbsenceClock.
"""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from reverse_clock import MovingClock
from plurality_rescue import PluralityRescue
from rank_absence_standard import (RankedAbsenceClock,
                                   RankedPluralityRescue, cohort)


class RankedAbsenceSkepticTests(unittest.TestCase):
    def test_owned_high_card_implies_lower_owned_values_absent(self):
        clock = RankedAbsenceClock(4, step=-1, horizon=1, reroute="all")
        # First-round FOUR ownership: seat 0 owns 1, 5, 9.
        # Revealing assigned 9 (outside certificate horizon)
        # implies missing 1 and 5, but does not imply missing 9.
        h = ((1, ((0, 9),), 1),)
        self.assertTrue({1, 5}.issubset(clock.public_absences(h)[0]))
        self.assertNotIn(9, clock.public_absences(h)[0])

    def test_unowned_future_card_implies_all_owned_missing(self):
        clock = RankedAbsenceClock(4, step=-1, horizon=1, reroute="all")
        # Future unowned 8 ranks after every assigned future value.
        h = ((1, ((0, 8),), 1),)
        self.assertTrue({1, 5, 9}.issubset(clock.public_absences(h)[0]))

    def test_monopoly_override_protects_inference(self):
        clock = RankedAbsenceClock(4, step=-1, horizon=3, reroute="all")
        # An unowned 2 can be selected ahead of owned 1 as a
        # certified monopoly; hence 1 MUST NOT be called absent.
        h = ((1, ((0, 2),), 1),)
        self.assertNotIn(1, clock.public_absences(h)[0])

    def test_public_only_and_initial_book_unchanged(self):
        for n in (4, 5, 6):
            old = MovingClock(n, step=-1, horizon=1, reroute="all")
            new = RankedAbsenceClock(
                n, step=-1, horizon=1, reroute="all")
            for seed in range(6):
                hands = deal(n, Random(261400000 + seed))
                for p, hand in enumerate(hands):
                    self.assertEqual(
                        old(tuple(hand), 1, (), p, Random(seed)),
                        new(tuple(hand), 1, (), p, Random(seed)))
        four = RankedPluralityRescue()
        original = PluralityRescue()
        for seed in range(40):
            hands = deal(4, Random(261500000 + seed))
            for p, hand in enumerate(hands):
                self.assertEqual(
                    four(tuple(hand), 1, (), p, Random(1)),
                    original(tuple(hand), 1, (), p, Random(1)))

    def test_physical_audit_and_unequal_hands_all_primary_counts(self):
        # In the independent auditor ONLY we may inspect every actual
        # hand and retrospectively challenge the inferred absence.
        for n in (4, 5, 6):
            policy = (RankedPluralityRescue() if n == 4 else
                      RankedAbsenceClock(n, reroute="all"))
            inference = policy.baseline if n == 4 else policy
            for seed in range(261600000, 261600090):
                hands = deal(n, Random(seed))
                self.assertEqual(
                    Counter(v for h in hands for v in h),
                    Counter({v: 3 for v in range(1, 11)}))
                win, transcript = play(hands, policy, trace=True,
                                       cards_per_turn=1)
                self.assertEqual(independent_replay(hands, transcript) > 10,
                                 win)
                remain = [list(h) for h in hands]
                for r, (_target, reveals, _after) in enumerate(transcript):
                    self.assertEqual(
                        tuple(p for p, _ in reveals),
                        tuple(p for p,h in enumerate(hands) if len(h)>r))
                    for p,v in reveals:
                        self.assertIn(v, remain[p])
                        remain[p].remove(v)
                    absent = inference.public_absences(transcript[:r+1])
                    for p in range(n):
                        self.assertFalse(set(remain[p]) & absent[p],
                                         (n,seed,r,p,remain[p],absent[p]))

    def test_paired_small_smoke_reproducible(self):
        old, new = cohort(4, 261700000, 65, audit=8)
        old2, new2 = cohort(4, 261700000, 65, audit=8)
        self.assertEqual((old, new), (old2, new2))
        self.assertEqual(len(old), 65)


if __name__ == "__main__":
    unittest.main()
