"""Independent normalization, exact integer values and physical witness checks H640."""
import unittest
from math import factorial
from h640_four_exact_extinction_probability import (DEN,all_original_labelings,
    analyze,pattern_weight)
from h639_four_exact_rank_death import exact_witness
class H640Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=analyze()
    def test_exhaustive_original_physical_slot_normalization(self):
        self.assertEqual(all_original_labelings(),DEN)
        self.assertEqual(DEN,4386797336285844480000000)
        self.assertEqual(sum(x['numerator'] for x in self.r['low']['physical_integer_numerators']),
                         self.r['low']['numerator'])
    def test_exact_integer_probabilities(self):
        self.assertEqual(self.r['low']['numerator'],17225413184855715840000)
        self.assertEqual(self.r['high']['numerator'],17225413184855715840000)
        self.assertEqual(self.r['alternating']['numerator'],4817335273820160000)
        self.assertEqual([self.r[m]['feasible_patterns']
                          for m in ('low','high','alternating')],[8,8,7])
        self.assertAlmostEqual(self.r['alternating']['probability'],1.098144022741392e-6)
        self.assertAlmostEqual(self.r['low']['probability'],0.003926648956944954)
        self.assertLess(self.r['alternating']['expected_out_of_24000'],0.027)
    def test_independent_existence_witness_and_exact_weight(self):
        for mode in ('low','high','alternating'):
            x=self.r[mode]
            for c in x['physical_integer_numerators']:
                self.assertGreater(c['numerator'],0)
                self.assertIsNotNone(exact_witness(c['rank'],tuple(c['seats']),mode))
                self.assertEqual(c['numerator'],
                    pattern_weight(c['rank'],tuple(c['seats']),mode))
        self.assertEqual(pattern_weight(4,(0,1,2),'alternating'),0)
        self.assertEqual(pattern_weight(5,(0,2,3),'alternating'),
                         1792800248279040000)
if __name__=='__main__':unittest.main()
