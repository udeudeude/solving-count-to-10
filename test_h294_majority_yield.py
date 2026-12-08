"""H294 independent exact single-type deviation checks."""
import unittest
from h292_dual_opening import DEN,optimize,score
from h294_majority_yield import majority_yield_witnesses,report

class H294Independent(unittest.TestCase):
    def test_majority_yield_six_and_four_witnesses(self):
        expected={(4,1,2,1):75264,(4,1,2,2):70560,
                  (5,0,2,2):2700,(6,1,2,2):600}
        for n in (4,5,6):
            witnesses=majority_yield_witnesses(n)
            self.assertTrue(witnesses)
            for w in witnesses:
                self.assertGreaterEqual(w['private_rank1_copies'],2)
                self.assertGreaterEqual(w['private_rank2_copies'],1)
                self.assertGreaterEqual(w['benefit_integer_mass'],0)
                k=(n,w['seat'],w['private_rank1_copies'],
                   w['private_rank2_copies'])
                if k in expected:
                    self.assertEqual(w['benefit_integer_mass'],expected[k])
        got={(n,w['seat'],w['private_rank1_copies'],
              w['private_rank2_copies']):w['benefit_integer_mass']
             for n,x in report().items() for w in x}
        self.assertTrue(all(got[k]==v for k,v in expected.items()))

    def test_exact_counterfactual_and_no_exaggerated_scope(self):
        for n,seat,pair in ((4,1,(2,1)),(4,1,(2,2)),
                            (5,0,(2,2)),(6,1,(2,2))):
            tables=optimize(n)[0]
            self.assertEqual(tables[seat][pair],2)
            original=score(n,tables)[0]
            altered=[dict(x) for x in tables]
            altered[seat][pair]=1
            delta=original-score(n,altered)[0]
            self.assertGreater(delta,0)
            self.assertLess(delta,DEN)

if __name__=='__main__':
    unittest.main()
