"""H568 skeptical independent physical and chronological replay checks."""
from collections import Counter
import unittest

from h568_adversarial_full_game_rainbow import adversarial_hands, study
from h566_five_pair_math import forbidden_monopoly_witnesses


class H568AdversarialRainbow(unittest.TestCase):
    def test_adversarial_family_generator_invariants(self):
        for family in ("four_two_seam", "five_stranded", "five_global"):
            deals = list(adversarial_hands(family, games=30))
            self.assertEqual(len(deals), 30)
            for index, hands in deals:
                self.assertEqual(Counter(r for h in hands for r in h),
                                 Counter({r:3 for r in range(1,11)}))
                if family == "four_two_seam":
                    self.assertEqual(tuple(map(len,hands)), (8,8,7,7))
                    for value, seat in ((2,0),(3,0),(6,1),(7,1)):
                        self.assertEqual([s for s,h in enumerate(hands)
                                          if value in h], [seat])
                elif family == "five_stranded":
                    self.assertEqual(tuple(map(len,hands)), (6,)*5)
                    self.assertTrue(forbidden_monopoly_witnesses(hands))
                else:
                    self.assertEqual(tuple(map(len,hands)), (6,)*5)
                    self.assertEqual(hands[0], [4,4,4,8,8,8])
                    self.assertEqual(hands[1], [3,3,3,9,9,9])

    def test_unrestricted_rainbow_wins_three_adversarial_families(self):
        for family in ("four_two_seam", "five_stranded", "five_global"):
            with self.subTest(family=family):
                result = study(family, games=20, time_limit=10.0)
                self.assertEqual(result["independently_game_replayed_wins"], 20)
                self.assertEqual(result["unresolved_or_proved_infeasible"], [])


if __name__ == "__main__":
    unittest.main()
