"""H484 independent finite-state, legal-policy and original-deck skeptical tests."""
import unittest
from itertools import combinations, product
from math import comb
from random import Random

from h484_balanced_ten_coalition import (
    BLOCKS, RESPONSE, coalition, H484TenMutex, score_rank10_terminal,
    trial, paired_p)


def independent_two_row_score(copies, eager):
    """Separate physical two-row simulation, no call into analytic scorer."""
    hands = [[10]*c+[1]*(2-c) for c in copies]
    for step in range(2):
        simultaneous=[]
        for i,h in enumerate(hands):
            card=10 if step==0 and i in eager and 10 in h else min(h)
            simultaneous.append(card)
        for h,x in zip(hands,simultaneous):
            h.remove(x)
        if simultaneous.count(10)==1:
            return True
    return False


class H484Tests(unittest.TestCase):
    def test_complete_five_six_allocation_classes(self):
        expected={5:(50,30,40,45,6,1,15,0),
                  6:(77,42,57,69,15,3,27,0)}
        for n in (5,6):
            counts=dict.fromkeys(("total","min","pilot","balanced",
                                  "bal_only","pilot_only","bal_min_only","min_only"),0)
            for c in product(range(3),repeat=n):
                if not 1<=sum(c)<=3:continue
                outcomes={"min":independent_two_row_score(c,set()),
                          "pilot":independent_two_row_score(c,{0}),
                          "balanced":independent_two_row_score(c,coalition(n))}
                self.assertEqual(outcomes["pilot"],score_rank10_terminal(c,"pilot"))
                self.assertEqual(outcomes["balanced"],score_rank10_terminal(c,"balanced"))
                counts["total"]+=1
                for a in ("min","pilot","balanced"):
                    counts[a]+=int(outcomes[a])
                counts["bal_only"]+=int(outcomes["balanced"] and not outcomes["pilot"])
                counts["pilot_only"]+=int(outcomes["pilot"] and not outcomes["balanced"])
                counts["bal_min_only"]+=int(outcomes["balanced"] and not outcomes["min"])
                counts["min_only"]+=int(outcomes["min"] and not outcomes["balanced"])
            actual=tuple(counts[x] for x in ("total","min","pilot","balanced",
                            "bal_only","pilot_only","bal_min_only","min_only"))
            self.assertEqual(actual,expected[n])

    def test_uniform_distinct_singleton_owner_formula(self):
        for n in (5,6):
            eager=coalition(n); k=len(eager)
            for s in (2,3):
                actual=sum(0<len(set(holder)&eager)<s
                           for holder in combinations(range(n),s))
                want=comb(n,s) - (comb(k,s) if k>=s else 0) - (
                    comb(n-k,s) if n-k>=s else 0)
                self.assertEqual(actual,want)
                pilot=sum(0<len(set(holder)&{0})<s
                          for holder in combinations(range(n),s))
                self.assertGreater(actual,pilot)
                for k2 in range(n+1):
                    win2=comb(n,s)-(comb(k2,s) if k2>=s else 0)-(
                         comb(n-k2,s) if n-k2>=s else 0)
                    self.assertGreaterEqual(actual,win2)

    def test_pilot_balanced_not_pointwise_ordered(self):
        for n in (5,6):
            c=(1,1)+(0,)*(n-2)
            self.assertTrue(score_rank10_terminal(c,"pilot"))
            self.assertFalse(score_rank10_terminal(c,"balanced"))
            c=(0,1)+(0,)*(n-2)
            # One ten wins under either policy.
            self.assertTrue(score_rank10_terminal(c,"pilot"))
            self.assertTrue(score_rank10_terminal(c,"balanced"))

    def test_private_only_and_forced_final(self):
        for n in (4,5,6):
            policy=H484TenMutex(n,"balanced")
            hist=((1,tuple((j,1) for j in range(n)),1),)*RESPONSE[n]
            self.assertEqual(policy((3,10),10,hist,0,Random(3)),10)
            self.assertEqual(policy((3,10),10,hist,n-1,Random(3)),3)
            self.assertEqual(policy((10,),10,hist,n-1,Random(3)),10)
            if n in (5,6):
                self.assertEqual(policy((10,),10,hist+hist[:1],n-1,Random(4)),10)

    def test_original_physical_smoke_primary_counts(self):
        for n in (4,5,6):
            result=trial(n,BLOCKS[n][0],2)
            self.assertEqual(result["games"],2)
            for arm in ("champion","pilot","balanced"):
                raw=bytes.fromhex(result["flags_hex"][arm])
                self.assertEqual(len(raw),2)
                self.assertEqual(sum(raw),result["wins"][arm])

    def test_exact_pair_probability(self):
        self.assertEqual(paired_p(0,0),1.0)
        self.assertEqual(paired_p(2,1),1.0)
        self.assertEqual(paired_p(0,8),0.0078125)


if __name__=="__main__":
    unittest.main()
