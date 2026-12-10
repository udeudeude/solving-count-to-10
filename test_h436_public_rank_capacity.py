"""H436 independent capacity/brute feasibility and finite theorem tests."""
import unittest
from collections import Counter
from itertools import product
from h436_public_rank_capacity import (
    possible_public_cuts, make_rank_only_rows, exhaustive_rank_only_census,
)


def independent_brute_cuts(n,t,m):
    options=[tuple(range(k+1)) for k in m]
    valid=set()
    for a in product(*options):
        if sum(a)!=n:continue
        b=tuple(v-x for x,v in zip(a,m))
        for c in range(t-1,11):
            if all(a[v-1]==1 for v in range(t,c+1)) and all(b[v-1]==1 for v in range(c+1,11)):
                valid.add(c)
    return tuple(sorted(valid))


class H436Tests(unittest.TestCase):
    def test_exact_all_rank_count_vectors(self):
        self.assertEqual(exhaustive_rank_only_census(5),599)
        self.assertEqual(exhaustive_rank_only_census(6),2006)

    def test_brute_independent_rank_allocation(self):
        for n in (5,6):
            for t in range(2,9):
                for seed in range(12):
                    deck=[r for r in range(1,11) for _ in range(3)]
                    a=[deck[(7*seed+3*r)%len(deck)] for r in range(2*n)]
                    if max(Counter(a).values())>3:continue
                    m=tuple(Counter(a)[r] for r in range(1,11))
                    fast=possible_public_cuts(n,t,m)
                    slow=independent_brute_cuts(n,t,m)
                    self.assertEqual(fast,slow)
                    for c in fast:
                        first,last=make_rank_only_rows(n,t,m,c)
                        self.assertEqual(len(first),n)
                        self.assertEqual(len(last),n)

    def test_private_interval_obstruction_public_counts_still_feasible(self):
        for n in (5,6):
            rem=[(7,8),(9,10),(1,2),(3,4),(5,6)]
            if n==6:rem.append((1,2))
            m=tuple(Counter(v for h in rem for v in h)[r] for r in range(1,11))
            self.assertTrue(possible_public_cuts(n,7,m))

    def test_extinct_needed_rank_is_impossible(self):
        for n in (5,6):
            m=(2,)*n+(0,)*(10-n)
            self.assertEqual(possible_public_cuts(n,10,m),())

    def test_three_copy_bound_is_mathematically_sharp(self):
        # Counterfactual rank-only game with FOUR surviving copies:
        # n=5, t=7, needed multiplicities 4,4,1,1 (all needed alive).
        # No obsolete cards. Public cut capacity A(c) MUST equal 5.
        # A values jump from 6 to 4 due a 4-copy rank: no cut works.
        # This is NOT an original 3-copy-deck witness.
        n,t=5,7
        counts=(4,4,1,1)
        A=tuple((c-t+1) + sum(counts[r-t]-1 for r in range(c+1,11))
                for c in range(t-1,11))
        self.assertEqual(A,(6,4,2,3,4))
        self.assertNotIn(n,A)


if __name__=="__main__":unittest.main()
