"""Independent skeptical H293 entropy and exact original slot probability tests."""
import unittest
from math import log2
from collections import Counter
from h292_dual_opening import DEN,SIZES,optimize,default_table,worlds
from h293_information_projection import distribution,information,evaluate

class H293Independent(unittest.TestCase):
    def test_exact_mass_and_entropy_bounds(self):
        for n in (4,5,6):
            for table in (default_table(n),optimize(n)[0]):
                freq=distribution(n,table)
                self.assertEqual(sum(freq.values()),DEN)
                self.assertTrue(all(m>0 for m in freq.values()))
                self.assertTrue(all(len(key)==n for key in freq))
                observed=information(n,table)
                self.assertAlmostEqual(observed['entropy_bits'],
                                       -sum(p/DEN*log2(p/DEN)
                                            for p in freq.values()),12)
                self.assertLessEqual(observed['entropy_bits'],log2(len(freq)))

    def test_realized_nonmonotonic_information_and_progress(self):
        expected={
            4:(41,41,4.317736818669268,4.2120892043194935,
               6285300,6458564),
            5:(69,99,4.844629416939803,5.2115519443026335,
               5353640,5397020),
            6:(105,157,4.8974423606987365,5.472398224624336,
               4449000,4960100)}
        outcomes=evaluate()
        for n,(card0,card1,h0,h1,b0,b1) in expected.items():
            start=outcomes[n]['initial'];end=outcomes[n]['optimized']
            self.assertEqual((start['symbols'],end['symbols']),
                             (card0,card1))
            self.assertAlmostEqual(start['entropy_bits'],h0,11)
            self.assertAlmostEqual(end['entropy_bits'],h1,11)
            self.assertEqual((start['exact_both_count'],end['exact_both_count']),
                             (b0,b1))
            self.assertGreater(b1,b0)
        self.assertLess(outcomes[4]['entropy_change_bits'],0)
        self.assertGreater(outcomes[5]['entropy_change_bits'],0)
        self.assertGreater(outcomes[6]['entropy_change_bits'],0)

if __name__=='__main__':
    unittest.main()
