"""Skeptical checks of H633 original-card rank-two-information enumeration."""
import unittest
from h633_rank_two_channel import (
    SIZES, CASES, PHYSICAL, analyze, claimant,
    direct_weighted_profiles, slot_checked_profiles,
)


class H633Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = analyze()["cases"]

    def test_all_original_cards_and_independent_joint_enumerators(self):
        self.assertEqual(PHYSICAL, 11875500)
        self.assertEqual(SIZES[4], (8, 8, 7, 7))
        self.assertEqual(SIZES[5], (6,)*5)
        self.assertEqual(SIZES[6], (5,)*6)
        for players, _ in CASES:
            slots = slot_checked_profiles(SIZES[players])
            self.assertEqual(sum(slots.values()), PHYSICAL)
            self.assertEqual(slots, direct_weighted_profiles(SIZES[players]))
            self.assertTrue(all(sum(a) == sum(b) == 3 for a, b in slots))

    def test_independently_known_rank_one_marginals(self):
        for r in self.records:
            self.assertEqual(r["old"]["rank1_unique"]//2925,
                             {4:3108, 5:2836, 6:2560}[r["players"]])
            self.assertEqual(r["old"]["physical_mass"], PHYSICAL)
            self.assertEqual(r["old_given_unique"]["physical_mass"],
                             r["old"]["rank1_unique"])
        six = self.records[-1]
        self.assertAlmostEqual(six["old"]["mean_rank1_info"],
                               2.019890765089667, places=11)
        self.assertAlmostEqual(six["new"]["mean_rank1_info"],
                               2.475806941637625, places=11)

    def test_sender_information_is_not_increased(self):
        for r in self.records:
            j = r["additional_nominee"]
            for k in ("rank1_info_per_seat", "rank2_info_per_seat"):
                self.assertAlmostEqual(r["old"][k][j], r["new"][k][j],
                                       places=11)

    def test_specific_rank_two_information_gain_small(self):
        expected = {
            (4,1):0.0007439135527429475,
            (4,2):0.001151949848933187,
            (5,1):0.001664034116952353,
            (6,3):0.00258786353937819,
        }
        for r in self.records:
            self.assertAlmostEqual(r["change_rank2_info_bits"],
                expected[r["players"], r["additional_nominee"]], places=10)
            self.assertGreater(r["change_rank1_info_bits"],
                               100*r["change_rank2_info_bits"])
        for r in self.records[-2:]:
            self.assertLess(r["change_rank2_info_given_unique_bits"], 0)

    def test_four_short_additional_nominee_local_dominance(self):
        long, short = self.records[:2]
        self.assertEqual(long["new"]["rank1_unique"]//2925, 2044)
        self.assertEqual(short["new"]["rank1_unique"]//2925, 2121)
        self.assertGreater(short["new"]["mean_rank2_info"],
                           long["new"]["mean_rank2_info"])
        self.assertLess(short["new"]["cards_spent"], long["new"]["cards_spent"])
        self.assertLess(short["new"]["rank1_unique"],
                        long["old"]["rank1_unique"])

    def test_private_monopoly_and_public_nomination(self):
        self.assertEqual(claimant((0,0,3,0), {0}), (2,))
        self.assertEqual(claimant((1,0,1,1), {0}), (0,))
        self.assertEqual(claimant((1,0,1,1), {0,2}), (0,2))


if __name__ == "__main__":
    unittest.main()
