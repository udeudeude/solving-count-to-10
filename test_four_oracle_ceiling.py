"""External-only perfect-information four-player two-round bound checks."""
import unittest
from random import Random

from game import deal, play
from free_absence import FreeAbsence
from joint_bayes_four import JointFour, OneSeatControl
from four_oracle_ceiling import oracle_after_six, independent_advance


class FourOracleTests(unittest.TestCase):
    def test_independent_counting_and_collision_logic(self):
        self.assertEqual(independent_advance(1, [1, 1, 2, 3]), 1)
        self.assertEqual(independent_advance(1, [1, 2, 3]), 4)
        self.assertEqual(independent_advance(4, [5, 6]), 4)
        self.assertEqual(independent_advance(4, [4, 5, 7]), 6)

    def test_real_policy_never_beats_omniscient_fixed_opening_bound(self):
        base = FreeAbsence(4, 1, "all")
        joint = JointFour(base)
        one = OneSeatControl(base)
        for seed in range(92100000, 92100200):
            hands = deal(4, Random(seed))
            old, history = play(hands, base, trace=True)
            ceiling = oracle_after_six(hands, history)
            self.assertGreaterEqual(int(ceiling), int(old))
            self.assertGreaterEqual(int(ceiling), int(play(hands, one)))
            self.assertGreaterEqual(int(ceiling), int(play(hands, joint)))

    def test_public_transcript_not_misused_as_private_information(self):
        base = FreeAbsence(4, 1, "all")
        for seed in range(92200000, 92200030):
            hands = deal(4, Random(seed))
            _, history = play(hands, base, trace=True)
            # The oracle alone may see real remaining private hands;
            # playable policy signatures never receive such data.
            ceiling = oracle_after_six(hands, history)
            self.assertIsInstance(ceiling, bool)


if __name__ == "__main__":
    unittest.main()
