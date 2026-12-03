"""Skeptical tests of six-player local posterior endgame decisions."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from bayesian_endgame import (
    champion, absences_from_public, public_pool, sample_hidden, advance,
    BeliefEndgame, paired, cohort,
)
from final_round_reservation import independent_replay


class BeliefTests(unittest.TestCase):
    def test_public_pool_conserves_every_card(self):
        base = champion()
        for seed in range(40):
            initial = deal(6, Random(77000000 + seed))
            won, history = play(initial, base, trace=True)
            if len(history) < 4:
                continue
            remaining = [list(h) for h in initial]
            for _, moves, _ in history[:3]:
                for p, v in moves:
                    remaining[p].remove(v)
            for p in range(6):
                pool = public_pool(tuple(remaining[p]), history[:3])
                expected = Counter(x for q in range(6) if q != p
                                   for x in remaining[q])
                self.assertEqual(Counter(pool), expected)
                self.assertEqual(len(pool), 10)

    def test_negative_information_never_eliminates_real_card(self):
        base = champion()
        for seed in range(120):
            hands = deal(6, Random(77100000 + seed))
            won, history = play(hands, base, trace=True)
            left = [list(h) for h in hands]
            for r, (_, moves, _) in enumerate(history):
                absent = absences_from_public(history[:r])
                for p in range(6):
                    self.assertFalse(set(left[p]) & absent[p],
                                     (seed, r, p, absent[p], left[p]))
                for p, v in moves:
                    left[p].remove(v)

    def test_hypothetical_allocations_never_break_public_constraints(self):
        base = champion()
        tested = 0
        for seed in range(30):
            hands = deal(6, Random(77200000 + seed))
            _, history = play(hands, base, trace=True)
            if len(history) < 4:
                continue
            remaining = [list(h) for h in hands]
            for _, moves, _ in history[:3]:
                for p, v in moves:
                    remaining[p].remove(v)
            public = history[:3]
            absences = absences_from_public(public)
            for player in range(6):
                pool = public_pool(remaining[player], public)
                for sample in range(4):
                    imagined = sample_hidden(pool, player, absences,
                                             Random(104729 * seed+sample), True)
                    self.assertEqual(Counter(x for h in imagined.values()
                                             for x in h), Counter(pool))
                    self.assertEqual(set(imagined), set(range(6)) - {player})
                    self.assertTrue(all(len(h) == 2 for h in imagined.values()))
                    self.assertTrue(all(not (set(imagined[p]) & absences[p])
                                        for p in imagined))
                    tested += 1
        self.assertGreater(tested, 100)

    def test_counterfactual_count_is_not_unique_value_count(self):
        self.assertEqual(advance(3, [3, 3, 4, 5, 6, 6]), 3)
        self.assertEqual(advance(3, [3, 4, 4, 5, 7, 8]), 4)
        self.assertEqual(advance(3, [3, 4, 5, 6, 7, 8]), 9)

    def test_policy_only_changes_penultimate_round(self):
        base = champion()
        candidate = BeliefEndgame(base, samples=4)
        for seed in range(20):
            initial = deal(6, Random(77300000 + seed))
            _, history = play(initial, base, trace=True)
            for r in range(min(3, len(history))):
                remaining = [list(h) for h in initial]
                for _, moves, _ in history[:r]:
                    for p, v in moves:
                        remaining[p].remove(v)
                for p in range(6):
                    expected = base(tuple(remaining[p]), history[r][0],
                                    history[:r], p, Random(seed))
                    actual = candidate(tuple(remaining[p]), history[r][0],
                                       history[:r], p, Random(seed))
                    self.assertEqual(actual, expected)

    def test_public_only_rollout_legal_replay_and_stable(self):
        old = champion()
        protocols = {
            "old": old,
            "single": BeliefEndgame(old, "zero", 8, "win", True),
            "all": BeliefEndgame(old, "all", 8, "hybrid", True),
        }
        first = cohort(77400000, 36, protocols, audit=12)
        repeat = cohort(77400000, 36, protocols, audit=0)
        self.assertEqual(first, repeat)
        for x in first.values():
            self.assertEqual(len(x), 36)
        a = first["all"]
        b = first["old"]
        rescue, regress, delta, half = paired(a,b)
        self.assertEqual(rescue-regress, sum(a)-sum(b))
        self.assertGreaterEqual(half, 0)

    def test_unconstrained_sampler_is_legal_private_hypothesis(self):
        pool = [1,2,2,3,4,5,6,7,8,9]
        absent = [set(range(1,11)) for _ in range(6)]
        # Ignore absences deliberately for the control; still conserve counts.
        proposed = sample_hidden(pool, 0, absent, Random(1), constrained=False)
        self.assertEqual(Counter(x for h in proposed.values() for x in h),
                         Counter(pool))


if __name__ == "__main__":
    unittest.main()
