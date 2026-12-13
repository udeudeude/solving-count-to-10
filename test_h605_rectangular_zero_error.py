"""H605 independent finite-cover skepticism; brute BFS, not H605 branch search."""
import json
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal
from h605_rectangular_zero_error import (
    all_safe_boxes,minimal_cover,components,original_case,original_winners,CAP
)


def independent_bfs(options,w):
    rows,boxes=all_safe_boxes(options,w)
    full=(1<<len(rows))-1
    frontier={0}
    depth=0
    while full not in frontier:
        depth+=1
        next_set={state|mask for state in frontier for mask in boxes}
        assert next_set!=frontier and depth<=len(rows)
        frontier=next_set
    return depth


class H605Tests(unittest.TestCase):
    def test_all_255_binary_three_seat_sets_independent_oracle(self):
        opts=((0,1),)*3
        rows=list(product(*opts))
        for mask in range(1,256):
            w=[r for i,r in enumerate(rows) if mask&(1<<i)]
            cert=minimal_cover(opts,w)
            exact=independent_bfs(opts,w)
            self.assertEqual(cert["k"],exact,mask)
            self.assertGreaterEqual(exact,components(w))
            self.assertEqual(cert["bits"],(exact-1).bit_length())
            observed=set()
            for box in cert["witness_boxes"]:
                covered=set(product(*box))
                self.assertTrue(covered<=set(w))
                observed.update(covered)
            self.assertEqual(observed,set(w))

    def test_connected_L_requires_multiple_modes(self):
        opts=((0,1),)*3
        w=((0,0,0),(0,0,1),(0,1,0))
        self.assertEqual(components(w),1)
        self.assertEqual(minimal_cover(opts,w)["k"],2)

    def test_disconnected_parity_and_full_product(self):
        opts=((0,1),)*3
        parity=((1,0,0),(0,1,0),(0,0,1))
        self.assertEqual(components(parity),3)
        self.assertEqual(minimal_cover(opts,parity)["k"],3)
        face=tuple(product((0,1),(0,1),(0,)))
        self.assertEqual(minimal_cover(opts,face)["k"],1)

    def test_original_4_5_6_rules(self):
        for p,c in CAP.items():
            hands=deal(p,Random(60500+p))
            self.assertEqual(tuple(map(len,hands)),
                             (8,8,7,7) if p==4 else (30//p,)*p)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({r:3 for r in range(1,11)}))
            self.assertEqual(c,7 if p==4 else 30//p)

    def test_real_original_positions_all_variants(self):
        with open("H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json") as f:
            source=json.load(f)["results"]
        with open("H602_CAPTURED_VERIFIED_WINNING_BASIN_TOPOLOGY.json") as f:
            topo=json.load(f)["variants"]
        for p,key,seed in ((4,"four",20589340035),(5,"five",20589350024),
                           (6,"six",20589360036)):
            case=next(x for x in source[key]["cases"] if x["seed"]==seed)
            old=next(x for x in topo[str(p)]["all_cases"] if x["seed"]==seed)
            result=original_case(p,case,old)
            self.assertEqual(result["winning_rows"],case["winning_joint_rows"])
            self.assertGreaterEqual(result["k"],result["components"])

    def test_reconstruction_recovers_original_six_modal_failure(self):
        with open("H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json") as f:
            source=json.load(f)["results"]["six"]["cases"]
        case=next(x for x in source if x["seed"]==20589360036)
        opts,w=original_winners(6,case)
        from h604_recombination_paradox import ballot_geometry
        geo=ballot_geometry(opts,w)
        self.assertTrue(geo["unique_mode"])
        self.assertTrue(geo["all_modal_combinations_fail"])


if __name__=="__main__":
    unittest.main()
