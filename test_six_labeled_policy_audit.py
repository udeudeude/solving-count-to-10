"""Full physical-copy posterior parity for the SIX shield protocol."""
from random import Random
import unittest

from game import deal, play
from policy_conditioned_posterior import actual_shield, PolicyConditionedPosterior
from six_labeled_policy_audit import literal_six_policy_scores


class SixLiteralAuditTests(unittest.TestCase):
    def test_independent_labeled_world_enumerator_reproduces_exact_scores(self):
        # Previously frozen altered-opening witness; no seed search is used.
        seed = 431600058
        policy = actual_shield(6)
        hands = deal(6, Random(seed))
        _, transcript = play(hands, policy, Random(seed+10_000_000),
                             cards_per_turn=1, trace=True)
        history = transcript[:3]
        remaining = [list(h) for h in hands]
        for _, moves, _ in history:
            for p,v in moves:
                remaining[p].remove(v)
        focal = 5
        own = tuple(remaining[focal])
        post = PolicyConditionedPosterior(6,policy,own,history,focal)
        self.assertTrue(post.supports(remaining))
        self.assertEqual(post.scores(),
                         literal_six_policy_scores(policy, own, history, focal))
        self.assertGreater(post.total,0)


if __name__ == "__main__":
    unittest.main()
