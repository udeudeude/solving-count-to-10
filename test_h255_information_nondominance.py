"""H255 skeptical complete physical original-deal witness verification."""
import unittest
from collections import Counter
from h255_information_nondominance import FIRST, original_world, prove, sender_output

class H255Tests(unittest.TestCase):
    def test_all_original_deal_worlds_and_attributable_prefix(self):
        expected={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
        for n in (4,5,6):
            for label in "ABC":
                hands,prefix=original_world(n,label)
                self.assertEqual(tuple(len(h) for h in hands),expected[n])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                self.assertEqual(prefix[0][1],tuple(enumerate(FIRST[n])))
                self.assertEqual(prefix[0][2],3)
    def test_exact_loss_and_gain_in_bit_per_world_pair(self):
        for n, row in prove().items():
            self.assertEqual((row["AB_bits_H251"],row["AB_bits_H253"]),(1,0))
            self.assertEqual((row["AC_bits_H251"],row["AC_bits_H253"]),(0,1))
            self.assertEqual(sender_output(n,"A"),(1,2,1))
            self.assertEqual(sender_output(n,"B"),(0,1,1))
            self.assertEqual(sender_output(n,"C"),(0,2,2))
    def test_bad_world_guard(self):
        for bad in (2,3,7):
            with self.assertRaises(ValueError):
                original_world(bad,"A")
        with self.assertRaises(ValueError):
            original_world(4,"D")

if __name__=="__main__":
    unittest.main()
