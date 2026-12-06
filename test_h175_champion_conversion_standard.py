"""Original game and exact accounting skepticism for H175."""
import unittest
from h175_champion_conversion_standard import cohort,pairing

class H175Checks(unittest.TestCase):
    def test_paired_decomposition(self):
        original=bytearray([0,1,1,0,0,1])
        promoted=bytearray([1,1,0,0,1,1])
        p=pairing(promoted,original)
        self.assertEqual(p["rescues"],2)
        self.assertEqual(p["regressions"],1)
        self.assertEqual(p["net"],1)
        self.assertAlmostEqual(p["delta_pp"],100/6,places=4)

    def test_unequal_sizes_and_all_three_primary_variants(self):
        for players in (4,5,6):
            data=cohort(players, 979500000+players*1000, 2,audit=2)
            for arm in ("previous","champion"):
                self.assertLessEqual(data["wins"][arm],data["feasible"][arm])
                self.assertEqual(
                    data["unconverted"][arm],
                    data["feasible"][arm]-data["wins"][arm])
            self.assertEqual(
                data["decomposition"]["actual_net"],
                data["decomposition"]["physical_net"]
                  -data["decomposition"]["unconverted_net"])
            if players==6:
                self.assertEqual(data["decomposition"]["physical_net"],0)

    def test_rejects_unoptimized_three_and_bad_samples(self):
        with self.assertRaises(ValueError):
            cohort(3,1,2)
        with self.assertRaises(ValueError):
            cohort(4,1,1)
        with self.assertRaises(ValueError):
            pairing(bytearray([1]),bytearray([0]))

if __name__=="__main__":
    unittest.main()
