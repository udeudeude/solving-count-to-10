"""H552 skeptical exhaustive frontier tests."""
import unittest
from h552_rank_information_pareto import exact_frontier
class ParetoTests(unittest.TestCase):
    def test_all_4_5_6_charts_and_nontrivial_data(self):
        for n in (4,5,6):
            a=exact_frontier(n)
            self.assertEqual(a["tested_masks"],2**n)
            self.assertTrue(0<a["pareto_count"]<=2**n)
            self.assertIn(a["risk_mask"],range(2**n))
            self.assertIn(a["throughput_mask"],range(2**n))
            for mask in a["pareto_masks"]:
                self.assertIn(str(mask),a["frontier_coordinates"])
                self.assertGreaterEqual(a["frontier_coordinates"][str(mask)]["survival"],0)
    def test_risk_and_throughput_are_same_for_four(self):
        a=exact_frontier(4)
        self.assertEqual(a["risk_mask"],a["throughput_mask"])
        self.assertEqual(a["risk"]["survival"],a["throughput"]["survival"])
if __name__=="__main__":unittest.main()
