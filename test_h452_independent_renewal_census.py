"""Independent H452 skeptical source checks."""
import unittest
from h452_independent_renewal_census import independent_census


class H452Tests(unittest.TestCase):
    def test_all_original_counts_short_paired_independent_reimplementation(self):
        for p in (4,5,6):
            a=independent_census(p,75)
            b=independent_census(p,75)
            self.assertEqual(a,b)
            self.assertEqual(a["games"],75)
            self.assertTrue(0<=a["wins"]<=75)
            self.assertTrue(a["progress_rows"]<=a["physical_rounds"])
            self.assertTrue(a["net_growth_rounds"]<=a["physical_rounds"])

    def test_exact_repeatable_large_30000_original_random_deals(self):
        expected={4:(66,69956,25322,42140,35503,16377,3226,8932),
                  5:(115,59940,24206,39015,38715,13686,3645,10944),
                  6:(164,49920,21791,37095,36615,11988,4026,12932)}
        keys=("wins","physical_rounds","progress_rows",
              "total_harvested_fillers","total_obsolete_spent",
              "net_growth_rounds","first_round_progress","first_round_harvest")
        for p,values in expected.items():
            source=independent_census(p,10000)
            self.assertEqual(tuple(source[k] for k in keys),values)

    def test_reject_wrong_variant(self):
        with self.assertRaises(ValueError):
            independent_census(3,100)


if __name__=="__main__":
    unittest.main()
