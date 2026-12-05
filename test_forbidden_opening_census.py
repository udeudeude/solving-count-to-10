"""Independent elementary checks for exact forbidden-action census."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb
import unittest

from forbidden_opening_census import physical_weight


class ForbiddenOpeningCensusTests(unittest.TestCase):
    def test_weight_matches_labeled_cartesian_multisets(self):
        # Independently enumerate a six-card labeled deck of two triple values.
        labels=[(value,copy) for value in (1,2) for copy in range(3)]
        literal=Counter(tuple(sorted(v for v,_ in selected))
                        for k in range(7)
                        for selected in combinations(labels,k))
        for h in range(7):
            summed=0
            for hand in combinations_with_replacement((1,2),h):
                w=physical_weight(hand)
                self.assertEqual(w,literal[hand])
                summed+=w
            self.assertEqual(summed,comb(6,h))

    def test_three_copy_boundary(self):
        self.assertEqual(physical_weight((1,1,1,1,2)),0)
        self.assertEqual(physical_weight((1,1,1,2,2)),3)
        self.assertEqual(physical_weight((1,1,2,2,3)),27)

    def test_zero_without_a_guaranteed_natural_certificate(self):
        # A hidden-hand observer must not be consulted by a live policy.
        # The census runs on literal local hands with a public empty trace.
        import inspect
        import forbidden_opening_census
        source=inspect.getsource(forbidden_opening_census.census)
        self.assertIn("ref(hand,1,(),seat,Random(0))",source)
        self.assertNotIn("hands[other]",source)


if __name__=="__main__":
    unittest.main()
