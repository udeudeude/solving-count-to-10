"""Regression: the focal player's own past likelihood is not optional.

A hypothetical posterior may normalize over all opponents even though the
observer's own historical move was impossible under the claimed protocol.
That normalizer does not rescue the invalid model.
"""
import unittest
from random import Random

from game import deal, play, highest
from exact_belief import prior_play_compatible
from policy_conditioned_posterior import PolicyConditionedPosterior


class FocalIncompatible:
    def __call__(self, hand, target, history, player, rng):
        if player == 0 and not history:
            return min(hand)
        return max(hand)


class FocalLikelihoodAudit(unittest.TestCase):
    def test_nonzero_opponent_normalizer_does_not_validate_focal_history(self):
        seed = 900620001
        hands = deal(5, Random(seed))
        _, hist = play(hands, highest, trace=True, cards_per_turn=1)
        self.assertGreater(len(hist), 4)
        history = hist[:4]
        left = [list(h) for h in hands]
        for _, moves, _ in history:
            for seat, val in moves:
                left[seat].remove(val)
        model = FocalIncompatible()
        self.assertFalse(prior_play_compatible(model, tuple(sorted(left[0])),
                                               history, 0))
        posterior = PolicyConditionedPosterior(5, model, left[0], history, 0)
        # All four other seats played their true highest-card policy, so
        # the *opponent-only* partition function is strictly positive.
        self.assertGreater(posterior.total, 0)
        self.assertFalse(posterior.supports(left))


if __name__ == "__main__":
    unittest.main()
