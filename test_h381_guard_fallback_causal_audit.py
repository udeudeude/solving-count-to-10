"""H381 independent legality, classifier conservation and mismatch skepticism."""
import unittest
from random import Random
from game import deal,play
from h222_coherent_guard_six import H222GuardedSix
from h381_guard_fallback_causal_audit import (
    classify,physical_remainder,cohort,SEEDS,MODES)

class H381Skeptic(unittest.TestCase):
    def test_public_private_remaining_six_exact_card_conservation(self):
        for seed in (1512600000,1513600000):
            hands=deal(6,Random(seed))
            for mode in MODES:
                won,hist=play(hands,H222GuardedSix(mode),trace=True)
                self.assertGreaterEqual(len(hist),3)
                remain=physical_remainder(hands,hist[:3])
                self.assertEqual(tuple(map(len,remain)),(2,)*6)
                result=classify(hist[:3],remain,mode)
                self.assertIn(result["reason"],(
                    "already_won","extinct","capped","eligible"))
                if result["reason"]=="extinct":
                    self.assertFalse(result["physical_possible"])
                if result["reason"]=="already_won":
                    self.assertTrue(result["physical_possible"])

    def test_two_original_small_cohorts_and_guards(self):
        for start in SEEDS:
            result=cohort(start,2,2)
            self.assertEqual(result["count"],2)
            self.assertTrue(result["all_original_complete_games_physically_replayed"])
            for mode in MODES:
                groups=result["classification"][mode]
                self.assertEqual(sum(groups[k]["count"] for k in (
                    "already_won","extinct","capped","eligible")),2)
                self.assertLessEqual(result["true_wins"][mode]["wins"],
                                     groups["physical_possible"]["count"])
        with self.assertRaises(ValueError):
            cohort(SEEDS[0]+1,2,2)

if __name__=="__main__":
    unittest.main()
