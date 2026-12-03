"""Verify pairwise Bayesian team escapes are sound and strictly improving."""
import unittest
from random import Random

from game import deal, play
from free_absence import FreeAbsence
from joint_bayes_four import JointFour, public_plan
from pair_flip_four import PairFour, pair_plan
from final_round_reservation import independent_replay


def state(seed):
    hands = deal(4, Random(seed))
    _, history = play(hands, FreeAbsence(4, 1, "all"), trace=True)
    if len(history) <= 6:
        return None
    remaining = [list(h) for h in hands]
    for before, moves, after in history[:6]:
        for p, v in moves:
            remaining[p].remove(v)
    return hands, history[:6], remaining


class PairedEscapeTests(unittest.TestCase):
    def test_two_seat_escape_overcomes_real_local_trap(self):
        example = state(92500264)
        self.assertIsNotNone(example)
        _, history, remaining = example
        _, (before, after, escapes) = pair_plan(history)
        self.assertGreater(escapes, 0)
        self.assertGreater(after, before)
        self.assertEqual((before, after), (2, 4))

    def test_exact_posterior_weak_dominance(self):
        checked = 0
        for seed in range(92800000, 92800120):
            s = state(seed)
            if s is None:
                continue
            _, history, remaining = s
            prior = public_plan(history)[1][1]
            enhanced = pair_plan(history)[1][1]
            self.assertGreaterEqual(enhanced, prior)
            checked += 1
        self.assertGreater(checked, 60)

    def test_public_only_and_replay(self):
        base = FreeAbsence(4, 1, "all")
        improved = PairFour(base)
        original = JointFour(base)
        for seed in range(92900000, 92900070):
            hands = deal(4, Random(seed))
            won, history = play(hands, improved, trace=True)
            self.assertEqual(independent_replay(hands, history) > 10, won)
            for i, (before, moves, after) in enumerate(history[:6]):
                self.assertEqual(
                    moves,
                    play(hands, base, trace=True)[1][i][1],
                    "early play must remain unchanged",
                )
            for p in range(4):
                self.assertEqual(
                    improved(tuple(hands[p]), 1, (), p, Random(0)),
                    original(tuple(hands[p]), 1, (), p, Random(0)),
                )


if __name__ == "__main__":
    unittest.main()
