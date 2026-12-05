"""Independent exhaustive Bernoulli mask checks and root uniqueness."""
import unittest
from fractions import Fraction
from itertools import product
from contention_opportunity_standard import (
    H98_COUNTS,success_probability,derivative_numerator,optimum)

class ContentionsMathTests(unittest.TestCase):
    def test_brute_force_all_mask_patterns(self):
        for k in range(1,5):
            for q in (Fraction(0),Fraction(1,5),Fraction(1,2),Fraction(4,5),Fraction(1)):
                brute=sum((q**sum(mask)*(1-q)**(k-sum(mask))
                    for mask in product((0,1),repeat=k) if sum(mask)==1),Fraction(0))
                self.assertEqual(success_probability({k:1},q),brute)
    def test_unique_maximizer_for_each_empirical_mixture(self):
        for players,f in H98_COUNTS.items():
            a=[f.get(i,0) for i in range(1,5)]
            # Under t=q/(1-q), (1+t)^3*S'(q) has coefficients:
            c=[a[0]+2*a[1]+3*a[2]+4*a[3],
               3*a[0]+2*a[1]-3*a[2]-12*a[3],
               3*a[0]-2*a[1]-6*a[2],a[0]-2*a[1]]
            # +,+,-,-: exactly one positive root by Descartes' rule.
            self.assertGreater(c[0],0);self.assertGreater(c[1],0)
            self.assertLess(c[2],0);self.assertLess(c[3],0)
            q,p=optimum(f)
            self.assertTrue(Fraction(1,2)<q<Fraction(3,5))
            self.assertGreater(p,success_probability(f,Fraction(1,players)))
            self.assertGreaterEqual(p,success_probability(f,Fraction(1,2)))
            self.assertGreater(derivative_numerator(f,q-Fraction(1,10000)),0)
            self.assertLess(derivative_numerator(f,q+Fraction(1,10000)),0)
    def test_validation(self):
        for frequencies,q in (({},Fraction(1,2)),({1:0},Fraction(1,2)),
                              ({0:1},Fraction(1,2)),({1:1},Fraction(2))):
            with self.assertRaises(ValueError):success_probability(frequencies,q)
if __name__=="__main__":unittest.main()
