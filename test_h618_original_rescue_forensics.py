"""Independently validate H618 physical original-deck reconstructions."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h618_original_rescue_forensics import actual_audit, masks
from h617_single_arm_oracle_envelope import analyze


class H618Skeptics(unittest.TestCase):
    def test_fixed_masks_identical_to_recorded_training(self):
        self.assertEqual(masks(5),(9,(9,13,6,3,9)))
        self.assertEqual(masks(6),(21,(7,13,7,21,21,11)))

    def test_selected_real_original_seeds_not_omniscient_policies(self):
        for n in (5,6):
            atlas=analyze(n)
            cases=atlas["all_champion_loss_rescues"]
            self.assertEqual(len(cases),8 if n==5 else 7)
            for seed,winners in cases.items():
                r=actual_audit(n,int(seed),winners)
                self.assertEqual(r["actual_winning_alternatives"],winners)
                self.assertEqual(r["rows"]["champion"]["winner"],False)
                self.assertEqual(r["rows"][winners[0]]["winner"],True)
                self.assertEqual(len(r["rows"]["champion"]["row"]),n)
                self.assertIn(r["offline_remaining_target_ownership"],
                              ("split","private_double"))

    def test_falsify_tampered_source_winner_flags(self):
        n=6
        seed,winners=next(iter(analyze(n)["all_champion_loss_rescues"].items()))
        self.assertTrue(winners)
        with self.assertRaises(AssertionError):
            actual_audit(n,int(seed),[])

    def test_invalid_three_and_four_cases(self):
        for n in (3,4):
            with self.assertRaises(ValueError):
                masks(n)
            with self.assertRaises(ValueError):
                actual_audit(n,123,[])


if __name__=="__main__":
    unittest.main()
