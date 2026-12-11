"""H486 independently weighted two-card slot allocation proof for five/six."""
import unittest
from itertools import product
from math import comb, prod

from h484_balanced_ten_coalition import coalition,score_rank10_terminal


def physical_rankten_score(c, active):
    hands=[[10]*x + [1]*(2-x) for x in c]
    for step in range(2):
        played=[10 if step==0 and i in active and 10 in h else min(h)
                for i,h in enumerate(hands)]
        for h,x in zip(hands,played):
            h.remove(x)
        if played.count(10)==1:
            return True
    return False


class H486Tests(unittest.TestCase):
    def test_exact_slot_weighting_and_formula(self):
        expect={
            (5,1):(10,10,10,10),(5,2):(45,5,21,29),
            (5,3):(120,40,88,112),
            (6,1):(12,12,12,12),(6,2):(66,6,26,42),
            (6,3):(220,60,140,204)}
        for n in (5,6):
            for m in (1,2,3):
                vals=[]
                active_sets=[set(),{0},coalition(n)]
                for c in product((0,1,2),repeat=n):
                    if sum(c)!=m:continue
                    weight=prod(comb(2,x) for x in c)
                    vals.append((weight,c))
                totals=[sum(w for w,c in vals)]
                for A in active_sets:
                    totals.append(sum(w*physical_rankten_score(c,A) for w,c in vals))
                self.assertEqual(tuple(totals),expect[n,m])
                self.assertEqual(totals[0],comb(2*n,m))
                for w,c in vals:
                    self.assertEqual(physical_rankten_score(c,{0}),
                                     score_rank10_terminal(c,"pilot"))
                    self.assertEqual(physical_rankten_score(c,coalition(n)),
                                     score_rank10_terminal(c,"balanced"))
                if m==2:
                    self.assertEqual(totals[3],n+4*(n//2)*(n-n//2))
                if m==3:
                    k=n//2
                    self.assertEqual(totals[3],
                        2*n*(n-1)+8*(comb(n,3)
                        -(comb(k,3) if k>=3 else 0)
                        -(comb(n-k,3) if n-k>=3 else 0)))

    def test_balanced_optimum_among_all_fixed_size_coalitions(self):
        for n in (5,6):
            for m in (2,3):
                denominator=comb(2*n,m)
                scores=[]
                for k in range(n+1):
                    if m==2:
                        numerator=n+4*k*(n-k)
                    else:
                        numerator=(2*n*(n-1)+8*(comb(n,3)
                           -(comb(k,3) if k>=3 else 0)
                           -(comb(n-k,3) if n-k>=3 else 0)))
                    scores.append(numerator/denominator)
                self.assertEqual(max(scores),scores[n//2])
                self.assertEqual(max(scores),scores[(n+1)//2])

if __name__=="__main__":
    unittest.main()
