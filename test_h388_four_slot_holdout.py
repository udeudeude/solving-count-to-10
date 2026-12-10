"""Skeptical frozen H388 rules/seed/paired-score tests, separate from play."""
import unittest
from h388_four_slot_holdout import STARTS, GAMES, paired, cohort
from h384_early_slot_coherent_four import H384CoherentFour

class HoldoutTests(unittest.TestCase):
    def test_frozen_registration(self):
        self.assertEqual(STARTS, (20402600000, 20402650000))
        self.assertEqual(GAMES, 3000)
        self.assertGreaterEqual(STARTS[1]-STARTS[0],GAMES)
        with self.assertRaises(ValueError):
            cohort(20402500000,2,2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],3001,0)
    def test_paired_discordant_construction(self):
        x=paired([1,0,1,0],[0,1,1,0])
        self.assertEqual((x["rescues"],x["regressions"]), (1,1))
        self.assertAlmostEqual(x["exact_p_two_sided"],1.)
        x=paired([1]*10,[0]*10)
        self.assertEqual((x["rescues"],x["regressions"]),(10,0))
        self.assertAlmostEqual(x["exact_p_two_sided"],2/1024)
    def test_original_candidate_unchanged(self):
        self.assertEqual(H384CoherentFour("bayes").terminal,"bayes")

if __name__=="__main__":
    unittest.main()
