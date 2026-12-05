"""H129 prospective holdout contract, without touching frozen outcome seeds."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import frozen_h110_four, CorrectedFourTeam
from h129_holdout_four import exact_paired_p


class H129FrozenFourTests(unittest.TestCase):
    def test_exact_sign_probability(self):
        self.assertEqual(exact_paired_p(0, 0), 1)
        self.assertEqual(exact_paired_p(1, 1), 1)
        self.assertEqual(exact_paired_p(12, 0), 2/4096)
        self.assertEqual(exact_paired_p(0, 9), 2/512)

    def test_preexisting_rescue_witness_source_and_frozen_h110(self):
        for seed in (829500014, 829600000):
            hands = deal(4, Random(seed))
            a, hist_a = play(hands, frozen_h110_four(),
                             Random(seed+10000000), trace=True, cards_per_turn=1)
            b, hist_b = play(hands, CorrectedFourTeam(),
                             Random(seed+10000000), trace=True, cards_per_turn=1)
            self.assertFalse(a)
            self.assertTrue(b)
            self.assertEqual(hist_a[:6], hist_b[:6])
            self.assertEqual((independent_replay(hands, hist_a) > 10), a)
            self.assertEqual((independent_replay(hands, hist_b) > 10), b)


if __name__ == "__main__":
    unittest.main()
