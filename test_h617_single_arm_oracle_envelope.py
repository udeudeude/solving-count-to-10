"""Skeptical H617 retrospective envelope and original-source integrity tests."""
import unittest
from h617_single_arm_oracle_envelope import analyze, blocks, flags, ARMS


class H617Tests(unittest.TestCase):
    def test_original_flags_and_frozen_seeds(self):
        for n in (5,6):
            raw=blocks(n)
            self.assertEqual(len(raw),2)
            self.assertTrue(all(b["n_deals"]==200 for b in raw))
            for b in raw:
                self.assertTrue(all(len(flags(b,k))==200 for k in ARMS))
                self.assertTrue(b["full_game"]["independent_physical_replay"])

    def test_hindsight_oracle_is_not_false_improvement(self):
        expected={
            5:(199,207,8,("global","parity")),
            6:(94,101,7,("source","parity")),
        }
        for n,(champ,oracle,rescues,cover) in expected.items():
            r=analyze(n)
            self.assertEqual(r["observed_wins"]["champion"],champ)
            self.assertEqual(r["hindsight_single_arm_oracle_wins"],oracle)
            self.assertEqual(r["max_additional_rescues_in_this_frozen_portfolio"],rescues)
            self.assertEqual(r["best_subset_size"],2)
            self.assertIn(list(cover),r["all_minimum_rescue_covers"])
            self.assertTrue(all(arm != "champion" for winners
                                in r["all_champion_loss_rescues"].values()
                                for arm in winners))

    def test_unique_six_source_and_five_specific_reversals(self):
        six=analyze(6)
        self.assertEqual(len(six["exclusive_rescues_by_arm"]["source"]),4)
        self.assertEqual(len(six["exclusive_rescues_by_arm"]["parity"]),1)
        five=analyze(5)
        self.assertIn(20614150166,five["exclusive_rescues_by_arm"]["global"])
        self.assertIn("20614150195",five["all_champion_loss_rescues"])
        self.assertEqual(set(five["all_champion_loss_rescues"]["20614150195"]),
                         {"obsolete_only","parity"})

    def test_no_implicit_three_or_unverified_four_policy(self):
        from h617_single_arm_oracle_envelope import blocks
        for n in (3,4,7):
            with self.assertRaises(ValueError):
                blocks(n)

if __name__=="__main__":
    unittest.main()
