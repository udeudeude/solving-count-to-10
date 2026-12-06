"""Independent invariants for the H161 SIX offline-oracle decomposition."""
import unittest
from h161_six_feasibility_attribution import inspect_deal,cohort,exact_paired_p

class H161SixSkeptic(unittest.TestCase):
    def test_exact_small_discordance_probabilities(self):
        self.assertEqual(exact_paired_p(0,0),1.0)
        self.assertEqual(exact_paired_p(3,0),.25)
        self.assertEqual(exact_paired_p(2,2),1.0)
    def test_exact_physical_feasibility_upper_bound(self):
        for seed in (950600000,950600001,950600002):
            d=inspect_deal(seed,True)
            self.assertEqual(set(d),{"H126","H155"})
            for z in d.values():
                self.assertTrue(not z["win"] or z["feasible"])
                self.assertEqual(z["recoverable_loss"],z["feasible"] and not z["win"])
                self.assertTrue(not z["dead"] or not z["feasible"])
    def test_decomposition_invalid_sample(self):
        for n,audit in ((0,0),(1,0),(2,3),(1021,0)):
            with self.assertRaises(ValueError):cohort(0,n,audit)

if __name__=="__main__": unittest.main()
