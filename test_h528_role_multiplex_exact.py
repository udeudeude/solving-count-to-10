"""H528 independent mathematical and original-physical legality tests."""
import unittest
from fractions import Fraction
from random import Random
from collections import Counter
from game import deal
from h528_role_multiplex_exact import (CHARTS,choose_action,sizes,
    enumerate_physical,enumerate_seat_multinomial)

class H528Tests(unittest.TestCase):
    def test_legal_original_one_card_all_counts(self):
        for n in (4,5,6):
            for seed in range(60):
                hands=deal(n,Random(20410900000+n*1000+seed))
                self.assertEqual(tuple(map(len,hands)),sizes(n))
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({r:3 for r in range(1,11)}))
                for chart in CHARTS[n].values():
                    for seat,hand in enumerate(hands):
                        low=tuple(hand.count(r) for r in (1,2,3))
                        x=choose_action(chart[seat],low,len(hand)-sum(low))
                        if x==0:
                            self.assertTrue(any(c>=4 for c in hand))
                        else:
                            self.assertIn(x,hand)
    def test_forced_low_filler_and_priority(self):
        self.assertEqual(choose_action(0,(2,0,3),0),1)
        self.assertEqual(choose_action(0,(2,0,3),1),0)
        self.assertEqual(choose_action(6,(1,1,1),1),2)
        self.assertEqual(choose_action(4,(1,1,0),1),0)
        with self.assertRaises(ValueError):
            choose_action(0,(0,0,0),0)
    def test_independent_exact_algorithms_and_direction(self):
        expected={
          4:(Fraction(1918342,8254125),Fraction(67789,286143)),
          5:(Fraction(26882957,150225075),Fraction(21536,110055)),
          6:(Fraction(4539013,24036012),Fraction(4539013,24036012)),
        }
        for n in (4,5,6):
            a=enumerate_physical(n)
            for name,chart in CHARTS[n].items():
                b=enumerate_seat_multinomial(n,chart)
                self.assertEqual(a[name],b)
                self.assertGreaterEqual(b[0],b[1])
            self.assertEqual((a["disjoint_best"][1],
                              a["multiplex_no_triple"][1]),expected[n])
            self.assertEqual(a["multiplex_no_triple"][2],0)
            self.assertEqual(a["disjoint_best"][2],0)
            if n in (4,5):
                self.assertGreater(a["multiplex_no_triple"][1],a["disjoint_best"][1])
            else:
                self.assertEqual(a["multiplex_no_triple"][1],a["disjoint_best"][1])
            self.assertGreater(a["multiplex_exploratory"][2],0)

if __name__=="__main__":
    unittest.main()
