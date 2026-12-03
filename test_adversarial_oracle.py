"""Adversarial deal distribution and optional oracle integration tests."""
import unittest
from collections import Counter

try:
    from adversarial_oracle import adversarial_hands
    from omniscient_oracle import omniscient_plan
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "scipy"):
        raise
    adversarial_hands = None  # optional solver lives in a dedicated workflow


@unittest.skipIf(adversarial_hands is None, "optional numerical solver not installed")
class AdversarialOracleTests(unittest.TestCase):
    def test_balanced_deals_and_concentration(self):
        for players in (4, 5, 6):
            for seed in (99030001, 99030002, 99030003):
                clustered, high = adversarial_hands(players, seed, "cluster")
                dispersed, low = adversarial_hands(players, seed, "disperse")
                for hands in (clustered, dispersed):
                    self.assertEqual(Counter(x for hand in hands for x in hand),
                                     Counter({i: 3 for i in range(1, 11)}))
                    self.assertLessEqual(max(map(len, hands)) - min(map(len, hands)), 1)
                self.assertGreaterEqual(high, low)
                if players == 6:
                    self.assertTrue(omniscient_plan(clustered, time_limit=3)[0])
                    self.assertTrue(omniscient_plan(dispersed, time_limit=3)[0])


if __name__ == "__main__":
    unittest.main()
