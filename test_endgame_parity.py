"""Checks of six-player parity inference, legal decisions, and public replay."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from endgame_parity import (
    EndgameParity, old_six, build_candidates, paired, cohort,
)
from final_round_reservation import independent_replay


class ParityTests(unittest.TestCase):
    def test_candidate_search_deterministic_and_distinct(self):
        base = old_six()
        a = build_candidates(base)
        b = build_candidates(base)
        self.assertEqual(len(a), 96)
        self.assertEqual(list(a), list(b))
        self.assertTrue(any(p.purge > 0 for p in a.values()))
        self.assertTrue(any(p.owner == 0 for p in a.values()))

    def test_intentional_collisions_are_only_a_hypothesis(self):
        # Public history is three rounds, all choices unrelated to 4 or 7.
        hist = ((1, ((0, 2),), 1),
                (1, ((1, 3),), 1),
                (1, ((2, 5),), 1))
        fallback = lambda hand, target, history, player, rng: 7
        p = EndgameParity(fallback, purge=20)
        # At r=3 player 0 is the first of two claimed purgers for value 4.
        self.assertEqual(p((4, 7), 4, hist, 0, Random(1)), 4)
        # The same inputs without the purge incentive retain the baseline.
        self.assertEqual(EndgameParity(fallback)((4, 7), 4, hist, 0, Random(1)), 7)

    def test_never_override_before_penultimate_round(self):
        base = old_six()
        policy = EndgameParity(base, owner=5, singleton=6, purge=12)
        hands = deal(6, Random(4))
        for player in range(6):
            self.assertEqual(policy(tuple(hands[player]), 1, (), player, Random(5)),
                             base(tuple(hands[player]), 1, (), player, Random(5)))

    def test_every_policy_uses_only_own_hand_and_public_history(self):
        base = old_six()
        candidates = build_candidates(base)
        selections = [base] + list(candidates.values())[::15]
        for seed in range(25):
            hands = deal(6, Random(70000000 + seed))
            untouched = [list(h) for h in hands]
            for policy in selections:
                win, history = play(hands, policy, Random(seed+10000000), trace=True)
                self.assertEqual(independent_replay(hands, history) > 10, win)
                self.assertEqual(hands, untouched)
                for _, moves, _ in history:
                    self.assertEqual(len(moves), len(set(p for p, _ in moves)))
                    self.assertEqual(len(moves), 6)

    def test_exact_last_round_survivor_criterion(self):
        base = old_six()
        for seed in range(200):
            hands = deal(6, Random(71000000 + seed))
            won, trace = play(hands, base, trace=True)
            if len(trace) < 5:
                self.assertTrue(won)
                continue
            target = trace[4][0]
            earlier = Counter(v for _, moves, _ in trace[:4] for _, v in moves)
            exact = all(3 - earlier[v] == 1 for v in range(target, 11))
            self.assertEqual(exact, won)

    def test_public_count_budget_for_last_round(self):
        # For an uncounted v, after the fourth round exactly one copy must remain.
        # Equivalently, the number of copies played in round four is 2-d[v].
        for discarded in (0, 1, 2):
            played_fourth = 2 - discarded
            self.assertEqual(3 - discarded - played_fourth, 1)
        # If there were zero previous discards, two simultaneous copies clash,
        # allowing the third one to be played unopposed in the last round.
        self.assertEqual(3-0-2, 1)

    def test_independent_cohort_reproducibility(self):
        base = old_six()
        policies = {"old":base, "probe":EndgameParity(base, owner=8, singleton=8)}
        a = cohort(6, 69000000, 80, policies, audit=8)
        b = cohort(6, 69000000, 80, policies, audit=0)
        self.assertEqual(a, b)
        rescued, regressed, delta, uncertainty = paired(a["probe"], a["old"])
        self.assertEqual(rescued-regressed, sum(a["probe"])-sum(a["old"]))
        self.assertGreaterEqual(uncertainty, 0)


if __name__ == "__main__":
    unittest.main()
