"""H566 independent strict-staircase SciPy check, separate from proof motifs."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from h566_five_pair_math import forbidden_monopoly_witnesses
from h566_five_staircase_milp import staircase_schedule, original_deal
from test_h566_five_pair_math import WITNESSES


class H566StrictScheduler(unittest.TestCase):
    def test_three_independent_rainbow_wins_but_staircase_impossible(self):
        for name, (hands, witness) in WITNESSES.items():
            with self.subTest(name=name):
                answer = staircase_schedule(hands, seconds=10.0)
                self.assertEqual(answer["status"], 2, answer)
                # A physically legal unrestricted winner independently exists:
                for seat in range(5):
                    self.assertEqual(Counter(row[seat] for row in witness),
                                     Counter(hands[seat]))
                def script(hand, target, history, player, rng):
                    return witness[len(history)][player]
                self.assertTrue(play(hands, script, Random(42),
                                     cards_per_turn=1))

    def test_original_seed_fixture_is_seam_monopoly(self):
        seed = 20601238622
        hands = original_deal(seed)
        self.assertEqual(hands, WITNESSES["MANDATORY_SEAM_COLLISION"][0])
        self.assertTrue(forbidden_monopoly_witnesses(hands))
        self.assertEqual(staircase_schedule(hands, seconds=10)["status"], 2)

    def test_positive_schedules_physically_replayed(self):
        for seed in range(20601260000, 20601260200):
            hands = deal(5, Random(seed))
            self.assertEqual(hands, original_deal(seed))
            result = staircase_schedule(hands, seconds=2)
            self.assertIn(result["status"], (0,2), result)
            if result["status"] != 0:
                continue
            rows = result["schedule"]
            for s in range(5):
                self.assertEqual(Counter(row[s] for row in rows),
                                 Counter(hands[s]))
            def script(hand, target, history, player, rng):
                return rows[len(history)][player]
            self.assertTrue(play(hands, script, Random(seed),
                                 cards_per_turn=1))


if __name__ == "__main__":
    unittest.main()
