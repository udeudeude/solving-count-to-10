"""H550 exact physical-card marginal skepticism."""
import unittest
from math import comb
from h550_public_action_information_atlas import hand_multisets,seat_information,atlas

class H550Tests(unittest.TestCase):
    def test_exact_combinatorial_partition(self):
        for total in (5,6,7,8):
            self.assertEqual(
                sum(__import__("math").prod(comb(3,v) for v in counts)
                    for counts in hand_multisets(total)),comb(30,total))
            self.assertTrue(all(sum(x)==total and max(x)<=3
                                for x in hand_multisets(total)))

    def test_physical_weights_and_conditional_entropy(self):
        for n,seat in ((4,0),(4,3),(5,3),(6,5)):
            from h543_four_rank_mask_trial import RISK
            d=seat_information(n,seat,RISK[n])
            self.assertEqual(d["physical_weight"],comb(30,d["cards"]))
            for r in range(1,5):
                x=d["rank_information"][str(r)]
                self.assertLessEqual(x["mutual_information_bits"],x["prior_entropy_bits"]+1e-8)
                self.assertGreaterEqual(x["mutual_information_bits"],-1e-8)
                self.assertAlmostEqual(x["prior_entropy_bits"],
                                       x["conditional_entropy_bits"]+x["mutual_information_bits"])

    def test_four_has_identical_risk_and_throughput_charts(self):
        x=atlas()["data"]
        self.assertEqual(x["4"]["risk"],x["4"]["throughput"])
        for n in ("4","5","6"):
            self.assertGreaterEqual(x[n]["risk"]["mean_rank4_mutual_information_bits"],0)

if __name__=="__main__":unittest.main()
