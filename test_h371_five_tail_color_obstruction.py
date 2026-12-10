"""Independent exhaustive and physical-deal skeptic for H371."""
import unittest
from collections import Counter
from itertools import product
from h371_five_tail_color_obstruction import RESIDUAL,terminal_profiles,physical_champion_prefix

class H371Skeptic(unittest.TestCase):
    def test_each_of_all_32_terminal_charts_exact(self):
        rows=terminal_profiles()
        self.assertEqual(len({r[0] for r in rows}),32)
        self.assertEqual(Counter(r[3] for r in rows),
                         {3:16,4:8,5:4,6:2,7:1,8:1})
        self.assertEqual(sum(r[4]>10 for r in rows),0)
        self.assertEqual(max(r[4] for r in rows),10)
        self.assertEqual([(r[1],r[2]) for r in rows if r[4]==10],
                         [((7,3,4,5,6),(8,9,10,10,1))])

    def test_full_physical_champion_prefix_not_synthetic(self):
        public=physical_champion_prefix()
        self.assertEqual(len(public),4)
        self.assertEqual(public[-1][2],3)
        self.assertEqual(tuple(len(x) for x in RESIDUAL),(2,)*5)

if __name__=="__main__":
    unittest.main()
