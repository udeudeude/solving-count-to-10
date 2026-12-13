"""H624 independent controls for exact binary hyperedge cuts and card replay."""
import unittest
from collections import Counter
from itertools import combinations

from h624_target_colored_alphabets import (
    ARCHIVE, BLOCKS, CAP, GAMES, MASKS, PARITY,
    best_mask, bit, original_sites, split,
)


class H624Tests(unittest.TestCase):
    def test_exact_256_colorings_with_color_one_pinned(self):
        self.assertEqual(len(MASKS), 256)
        self.assertEqual(len(set(MASKS)), 256)
        self.assertEqual([bit(r, PARITY) for r in range(1, 10)],
                         [0, 1, 0, 1, 0, 1, 0, 1, 0])
        for mask in MASKS:
            self.assertEqual(bit(1, mask), 0)
            self.assertEqual(sum(bit(r, mask) << (r-2)
                                 for r in range(2,10)), mask)

    def test_triangle_forbids_universal_bit_despite_two_safe_symbols(self):
        triangle = ((1, 2), (1, 3), (2, 3))
        # Manual independent enumeration of the 2^3 possible full rank labels.
        independent = max(sum(len({(colors >> (v-1)) & 1
                                   for v in s}) == 2 for s in triangle)
                          for colors in range(8))
        self.assertEqual(independent, 2)
        mask, score = best_mask(triangle)
        self.assertEqual(score, independent)
        self.assertEqual(score, 2)
        self.assertTrue(all(len(s) == 2 for s in triangle))
        self.assertFalse(all(split(s, mask) for s in triangle))

    def test_public_target_clock_can_unlock_incompatible_codes(self):
        target3 = [(1, 2)]
        target4 = [(1, 3), (2, 3)]
        full_mask, global_max = best_mask(target3 + target4)
        a, a_score = best_mask(target3)
        b, b_score = best_mask(target4)
        self.assertEqual(global_max, 2)
        self.assertEqual(a_score+b_score, 3)
        self.assertEqual(sum(split(s,full_mask) for s in target3+target4),2)
        self.assertTrue(all(split(s,a) for s in target3))
        self.assertTrue(all(split(s,b) for s in target4))

    def test_color_complement_and_hyperedge_permutation_invariance(self):
        for mask in (0, 1, 13, 85, 117, 255):
            for size in (2, 3, 4):
                for sup in combinations(range(1, 8), size):
                    actual = split(sup, mask)
                    complement = len({1-bit(v, mask) for v in sup}) == 2
                    self.assertEqual(actual, complement)
                    self.assertEqual(split(tuple(reversed(sup)), mask), actual)

    def test_exact_independent_toy_with_repeated_supports(self):
        supports=[(1,2)]*4+[(1,3)]*3+[(2,3)]*2+[(1,2,3)]
        mask, score = best_mask(supports)
        # Independently enumerate only the three relevant rank colors,
        # with no pinned bit, and count multiplicities.
        independent=max(
            sum(len({(colors >> (rank-1)) & 1 for rank in s})==2
                for s in supports)
            for colors in range(8))
        self.assertEqual(score, independent)
        self.assertEqual(sum(split(s,mask) for s in supports), independent)

    def test_registered_original_physical_deals_not_diverted(self):
        self.assertEqual(CAP,{4:7,5:6,6:5})
        self.assertEqual(GAMES,150)
        self.assertIn("H623_CAPTURED_VERIFIED",ARCHIVE)
        seen=set()
        for n in (4,5,6):
            for block in BLOCKS[n]:
                seeds=set(range(block,block+GAMES))
                self.assertFalse(seen.intersection(seeds))
                seen.update(seeds)

    def test_independent_original_h623_site_witnesses(self):
        # Exact source seeds H623 had already published before H624 code.
        for n,seed in ((4,20627000002),
                       (5,20628000002),
                       (6,20629000005)):
            won, sites, alphabet, target_count=original_sites(n,seed)
            self.assertTrue(sites)
            self.assertEqual(sum(alphabet.values()),len(sites))
            self.assertEqual(target_count,sum(s["target_holder"] for s in sites))
            for s in sites:
                self.assertLess(s["baseline"],s["target"])
                self.assertGreaterEqual(len(s["support"]),2)
                self.assertIn(s["baseline"],s["support"])
                self.assertTrue(all(v<s["target"] for v in s["support"]))


if __name__=="__main__":
    unittest.main()
