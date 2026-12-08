"""Skeptical H274 independent weighted-world enumerator."""
import unittest
from itertools import combinations, combinations_with_replacement
from random import Random
from fractions import Fraction
from collections import Counter
from h274_posterior_pair_identity import scores

class H274ProofChecks(unittest.TestCase):
    def test_every_pair_every_count_arbitrary_nonuniform_belief(self):
        for players in (4,5,6):
            worlds=list(combinations_with_replacement(range(players),2))
            for run in range(13):
                rng=Random(270000+100*players+run)
                mass={w:rng.randrange(10) for w in worlds}
                mass[worlds[0]]+=1
                total=sum(mass.values())
                for i,j in combinations(range(players),2):
                    for penalty in (0,1,3,10):
                        computed=scores(players,mass,i,j,penalty)
                        unique_single=unique_pair=coll=0
                        for w,weight in mass.items():
                            holders=Counter(w)
                            owner_claim=int(holders[i]>0)
                            pair_claim=int(holders[i]>0)+int(holders[j]>0)
                            owner_claim+=int(w[0]==w[1] and i not in w)
                            pair_claim+=int(w[0]==w[1] and i not in w and j not in w)
                            unique_single+=weight*int(owner_claim==1)
                            unique_pair+=weight*int(pair_claim==1)
                            coll+=weight*int(pair_claim==2)
                        self.assertEqual(computed["single_unique"],Fraction(unique_single,total))
                        self.assertEqual(computed["pair_unique"],Fraction(unique_pair,total))
                        self.assertEqual(computed["pair_collision"],Fraction(coll,total))
                        self.assertEqual(computed["increment"],Fraction(unique_pair-unique_single-penalty*coll,total))

    def test_exact_counterintuitive_example(self):
        worlds={(0,1):4,(1,2):3,(0,2):1,(1,1):2}
        a=scores(5,worlds,0,1)
        b=scores(5,worlds,0,2)
        self.assertEqual(a["increment"],Fraction(-1,10))
        self.assertEqual(b["increment"],Fraction(1,5))
        self.assertEqual(scores(5,worlds,0,1,3)["increment"],Fraction(-13,10))
        self.assertEqual(scores(5,worlds,0,2,3)["increment"],Fraction(-1,10))

    def test_invalid_worlds_rejected(self):
        for bad in ({(0,1):-3},{(0,9):1},{(1,0):1},{(0,0):0}):
            with self.assertRaises(ValueError):
                scores(5,bad,0,1)
        with self.assertRaises(ValueError):
            scores(5,{(0,1):1},0,0)

if __name__=="__main__":
    unittest.main()
