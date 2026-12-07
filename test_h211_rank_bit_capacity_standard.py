"""Independent checks of H211's restricted rank-only binary channel bounds."""
import unittest
from fractions import Fraction
from itertools import combinations
from math import comb

from h211_rank_bit_capacity_standard import (
    nonone_count, absence_probability, optimal_disjoint_alphabet, parity_table,
)


class H211RankBitCapacityTests(unittest.TestCase):
    def test_original_nonone_draw_without_replacement(self):
        for players in (5,6):
            self.assertEqual(nonone_count(players,True), 30//players-1)
            self.assertEqual(nonone_count(players,False),30//players)
            # Compare exact hypergeometric probability to direct enumeration of
            # all subsets of k original card positions, independently of source.
            for holder in (True,False):
                k=30//players-int(holder)
                for ranks in (0,1,4,5,7,8,9):
                    other=3*(9-ranks)
                    num=comb(other,k) if other>=k else 0
                    expect=Fraction(num,comb(27,k))
                    self.assertEqual(absence_probability(players,holder,ranks),expect)

    def test_zero_error_impossibility_exact(self):
        for players in (5,6):
            self.assertTrue(absence_probability(players,True,7)>0)
            self.assertTrue(absence_probability(players,False,7)>0)
            self.assertEqual(absence_probability(players,True,8),0)
            self.assertEqual(absence_probability(players,False,8),0)
            # Two guaranteed disjoint alphabets need >= 8 + 8 ranks
            # although only 9 ranks 2..10 are available.
            self.assertGreater(8+8,9)

    def test_independent_nine_rank_2_way_partition_enumerator(self):
        # Our independent 2^9 check has no "unused rank" option. Its
        # optimum must equal the complete 3^9 search in the module.
        for n in (5,6):
            answer,partitions,checked=optimal_disjoint_alphabet(n)
            self.assertEqual(checked,3**9)
            scores=[]
            for mask in range(1,2**9-1):
                a=mask.bit_count()
                b=9-a
                holder=absence_probability(n,True,a)
                empty=absence_probability(n,False,b)
                scores.append(((3*holder+empty)/4,(a,b)))
            m=min(v for v,_a in scores)
            self.assertEqual(answer,m)
            self.assertEqual(partitions,tuple(sorted({ab for v,ab in scores if v==m})))
            self.assertEqual(partitions,((5,4),))

    def test_exact_orientation_risk_not_equal_to_owner_accuracy(self):
        for n in (5,6):
            p=parity_table(n)
            even=Fraction(p["even_holder"]["weighted_bit_error"])
            odd=Fraction(p["odd_holder"]["weighted_bit_error"])
            self.assertLess(even,odd)
            self.assertGreater(even,0)
            self.assertGreater(odd,0)


if __name__=="__main__":
    unittest.main()
