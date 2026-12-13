"""Physical skeptical controls on H612 mechanism audit."""
import unittest
from collections import Counter
from game import deal, play
from random import Random
from h612_h611_five_forensics import residual, audit


class Tests(unittest.TestCase):
    def test_residual_counts_and_deck(self):
        initial = deal(5, Random(13))
        before = residual(initial, ())
        self.assertEqual(before, Counter({v: 3 for v in range(1, 11)}))
        self.assertEqual(sum(before.values()), 30)
        from standard_champions import champion_standard
        won, trace = play(initial, champion_standard(5), Random(17), trace=True)
        after = residual(initial, trace)
        self.assertEqual(sum(after.values()), 30 - 5 * len(trace))
        self.assertTrue(all(0 <= x <= 3 for x in after.values()))

    def test_small_registered_physical_dry_run(self):
        result = audit(games=2)
        self.assertEqual(result["games"], 2)
        self.assertEqual(sum(result["summary"].get("states_" + k, 0)
                             for k in ("split", "private_double",
                                       "early_end", "other_public_multiplicity")), 2)
        self.assertTrue(result["all_games_original_physical_independent_replay"])


if __name__ == "__main__":
    unittest.main()
