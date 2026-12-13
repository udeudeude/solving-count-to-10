"""H610: independent exhaustive binary-graph tests and original count checks."""
import unittest
from itertools import combinations
from random import Random
from h610_holder_graph_access import (
    pairs, success_count, brute_optimum, graph_coloring,
    original_primary_exact,
)


class HolderGraphTests(unittest.TestCase):
    def test_complete_primary_optima_and_parity(self):
        for n,target in ((4,4),(5,6),(6,9)):
            edges = pairs(n)
            best,masks = brute_optimum(n)
            self.assertEqual(best, n*n//4)
            self.assertEqual(len(edges),n*(n-1)//2)
            self.assertLess(best,len(edges))
            self.assertTrue(masks)
            self.assertIsNone(graph_coloring(n,edges))
            self.assertTrue(original_primary_exact(n)["legal_static_parity_reaches_optimum"])

    def test_triangle_obstructs_any_public_role_coin_atom(self):
        self.assertEqual(brute_optimum(3)[0],2)
        self.assertIsNone(graph_coloring(3,pairs(3)))
        for mask in range(8):
            self.assertLess(success_count(3,mask,pairs(3)),3)

    def test_even_cycle_constructs_guarantee(self):
        edges=((0,1),(1,2),(2,3),(0,3))
        mask=graph_coloring(4,edges)
        self.assertIsNotNone(mask)
        self.assertEqual(success_count(4,mask,edges),4)
        self.assertEqual(brute_optimum(4,edges)[0],4)
        self.assertIsNone(graph_coloring(5,((0,1),(1,2),(2,3),(3,4),(0,4))))

    def test_all_graphs_to_five_versus_independent_mask_oracle(self):
        for n in (2,3,4,5):
            edge_universe=pairs(n)
            for bits in range(1<<len(edge_universe)):
                edges=tuple(e for k,e in enumerate(edge_universe) if bits>>k&1)
                found=graph_coloring(n,edges)
                maximum=max(success_count(n,m,edges) for m in range(1<<n))
                self.assertEqual(found is not None, maximum==len(edges))
                if found is not None:
                    self.assertEqual(success_count(n,found,edges),len(edges))

    def test_random_six_graphs_versus_independent_mask_oracle(self):
        rng=Random(20261213)
        es=pairs(6)
        for _ in range(250):
            edges=tuple(e for e in es if rng.randrange(2))
            mask=graph_coloring(6,edges)
            optimum=max(success_count(6,m,edges) for m in range(64))
            self.assertEqual(mask is not None,optimum==len(edges))

    def test_scope_restricted_to_primary(self):
        with self.assertRaises(ValueError):
            original_primary_exact(3)


if __name__=="__main__":
    unittest.main()
