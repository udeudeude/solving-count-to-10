"""H487 skeptical physical proofs, exact max-cut, asymmetric counterexamples."""
import unittest
from itertools import combinations
from random import Random
from h487_public_hypercut import value,solve,singleton_winner


class H487Tests(unittest.TestCase):
    def test_exact_expected_score_matches_physical_two_rounds(self):
        for n in (5,6):
            r=Random(484000+n)
            states={s:r.randrange(7) for size in (2,3)
                    for s in combinations(range(n),size)}
            p={k:v for k,v in states.items() if len(k)==2}
            t={k:v for k,v in states.items() if len(k)==3}
            outcomes=[]
            for bits in range(1<<n):
                A={i for i in range(n) if bits>>i&1}
                physical=sum(w*singleton_winner(n,owners,A)
                             for owners,w in states.items())
                self.assertEqual(physical,value(n,A,p,t))
                outcomes.append(physical)
            best=solve(n,p,t)
            self.assertEqual(best["winning_mass"],max(outcomes))
            self.assertEqual(best["evaluated"],1<<(n-1))

    def test_uniform_symmetric_weights_favor_balanced(self):
        for n in (5,6):
            p={c:1 for c in combinations(range(n),2)}
            t={c:1 for c in combinations(range(n),3)}
            optimum=solve(n,p,t)
            self.assertIn(len(optimum["coalition"]),(n//2,(n+1)//2))

    def test_unequal_posterior_reverses_frozen_balanced_set(self):
        for n in (5,6):
            p={(0,1):100.0}
            optimum=solve(n,p,{})
            self.assertIn(0,optimum["coalition"])
            self.assertNotIn(1,optimum["coalition"])
            self.assertEqual(optimum["winning_mass"],100)
            self.assertEqual(value(n,set(range(n//2)),p,{}),0)

    def test_color_complement_invariance(self):
        for n in (5,6):
            p={c:c[0]+2*c[1]+1 for c in combinations(range(n),2)}
            t={c:c[0]+2*c[1]+3*c[2]+1
               for c in combinations(range(n),3)}
            for bits in range(1<<n):
                A={i for i in range(n) if bits>>i&1}
                self.assertEqual(value(n,A,p,t),
                                 value(n,set(range(n))-A,p,t))

if __name__=="__main__":
    unittest.main()
