"""Independent exhaustive H271 local certificate checks."""
import unittest
from itertools import combinations
from fractions import Fraction
from h271_certificate_ceiling import CAPACITIES,exact_ceiling,singleton_indistinguishability


class H271Checks(unittest.TestCase):
    def test_exact_fractions(self):
        expected={
            4:(Fraction(17,45),Fraction(7,45),Fraction(8,15),Fraction(7,15),Fraction(1,4)),
            5:(Fraction(13,35),Fraction(4,35),Fraction(17,35),Fraction(18,35),Fraction(2,11)),
            6:(Fraction(16,51),Fraction(5,51),Fraction(7,17),Fraction(10,17),Fraction(1,7))}
        cols=("owner_coverage","private_certificate_gain","maximum_coverage",
              "uncovered_vacant_split","vacancy_rescue_fraction")
        for n,expect in expected.items():
            self.assertEqual(tuple(exact_ceiling(n)[col] for col in cols),expect)

    def test_every_owner_every_slot_pair_never_collides(self):
        for n,caps in CAPACITIES.items():
            slots=[s for s,cap in enumerate(caps) for _ in range(cap)]
            for owner in range(n):
                result=exact_ceiling(n,owner)
                self.assertEqual(sum(result["counts"].values()),result["total"])
                for i,j in combinations(range(len(slots)),2):
                    copies=[0]*n
                    copies[slots[i]]+=1
                    copies[slots[j]]+=1
                    claim=[int(copies[s]>0) if s==owner else int(copies[s]==2)
                           for s in range(n)]
                    self.assertLessEqual(sum(claim),1)
                    self.assertEqual(sum(claim),int(copies[owner]>0 or 2 in copies))

    def test_private_singleton_witnesses(self):
        for n in CAPACITIES:
            for owner in range(n):
                cases=singleton_indistinguishability(n,owner)
                self.assertEqual(len(cases),n-1)
                for s,a,b in cases:
                    self.assertEqual(a[s],b[s])
                    self.assertEqual(a[owner],1)
                    self.assertEqual(b[owner],0)
                    self.assertEqual(sum(a),sum(b))


if __name__=="__main__":
    unittest.main()
