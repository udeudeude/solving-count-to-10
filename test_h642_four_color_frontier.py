"""Skeptical exact denominators, Pareto frontier and independent original physical first rows."""
import unittest
from collections import Counter
from random import Random
from itertools import permutations
from h642_four_color_frontier import analyze,DEN,fatal_pattern,count_through_four
from h640_four_exact_extinction_probability import all_original_labelings
from h637_tiered_filler_information import CHART
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=analyze()
    def test_exact_original_integer_normalization(self):
        self.assertEqual(DEN,all_original_labelings())
        self.assertEqual(DEN,4386797336285844480000000)
        self.assertEqual(len(self.r['rows']),16)
    def test_exact_pareto_and_winner(self):
        rows=self.r['rows']
        self.assertEqual([x['mask'] for x in rows if x['pareto_efficient']],[9,11,13,14,15])
        self.assertEqual(rows[9]['death_numerator'],4267013940510720000)
        self.assertEqual(rows[9]['reach_rank4_numerator'],723355576918046392320000)
        self.assertLess(rows[9]['death_probability'],rows[5]['death_probability'])
        self.assertGreater(rows[9]['reach_rank4_probability'],rows[5]['reach_rank4_probability'])
        self.assertAlmostEqual(rows[9]['death_probability'],0.0000009726945681341777)
        self.assertAlmostEqual(rows[9]['reach_rank4_probability'],0.16489377590679571)
        self.assertEqual(rows[0]['reach_rank4_numerator'],0)
        self.assertEqual(rows[15]['death_numerator'],rows[0]['death_numerator'])
    def test_independent_original_first_row_sampling(self):
        counts={mask:Counter() for mask in (0,5,9,15)}
        for j in range(3000):
            original=[r for r in range(1,11) for _ in range(3)]
            Random(20644300000+j).shuffle(original)
            hands=[original[s::4] for s in range(4)]
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            for mask in counts:
                moves=[]
                for s,hand in enumerate(hands):
                    c=Counter(hand)
                    choice=None
                    for r,nominees in enumerate(CHART[4],1):
                        if c[r]>=2 or (c[r]==1 and s in nominees):
                            choice=r;break
                    if choice is None:
                        future=[r for r in range(4,11) if c[r]]
                        if future:
                            choice=min(future) if mask&(1<<s) else max(future)
                        else:choice=max(r for r in (1,2,3) if c[r])
                    self.assertIn(choice,hand)
                    moves.append(choice)
                shown=Counter(moves)
                counts[mask]['reach4']+=int(all(shown[r]==1 for r in (1,2,3,4)))
                counts[mask]['death']+=int(any(shown[r]==3 for r in range(4,11)))
        self.assertEqual(counts[0]['reach4'],0)
        self.assertGreater(counts[9]['reach4'],counts[5]['reach4'])
        self.assertGreater(counts[15]['reach4'],counts[9]['reach4'])
        for mask in counts:
            self.assertLess(abs(counts[mask]['reach4']/3000-
                                self.r['rows'][mask]['reach_rank4_probability']),0.04)
if __name__=='__main__':unittest.main()
