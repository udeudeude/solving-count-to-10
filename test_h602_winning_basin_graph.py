"""Skeptical H602 graph and original STANDARD 4/5/6 tests."""
import json
import unittest
from collections import Counter
from math import prod
from random import Random
from game import deal, play
from h602_winning_basin_graph import physical_case, topology, study
from standard_champions import champion_standard

class H602GraphTests(unittest.TestCase):
    def test_xor_two_good_but_both_isolated(self):
        x=topology(((0,1),(0,1)),((0,0),(1,1)))
        self.assertEqual((x["all_rows"],x["good_rows"],x["winning_edges"],
                          x["winning_isolates"],x["loss_boundary_edges"]),
                         (4,2,0,2,4))
        self.assertEqual((x["good_components"],x["largest_good_component"]),(2,1))
        self.assertEqual(x["fixed_nontrivial_seats"],[])

    def test_two_good_adjacent_robust_face(self):
        x=topology(((0,1),(0,1)),((0,0),(1,0)))
        self.assertEqual((x["good_rows"],x["winning_edges"],x["winning_isolates"],
                          x["loss_boundary_edges"],x["good_components"]),
                         (2,1,0,2,1))
        self.assertEqual(x["fixed_nontrivial_seats"],[1])

    def test_all_good_and_duplicates(self):
        opts=((1,1,2),(3,4),(7,))
        from itertools import product
        x=topology(opts,product((1,2),(3,4),(7,)))
        self.assertEqual((x["all_rows"],x["good_rows"],x["winning_edges"],
                          x["winning_isolates"],x["loss_boundary_edges"]),
                         (4,4,4,0,0))
        self.assertEqual(x["largest_good_component"],4)
        self.assertEqual(x["fixed_nontrivial_seats"],[])

    def test_empty_and_invalid_good(self):
        x=topology(((1,2),(5,6)),())
        self.assertEqual(x["winning_edges"],0)
        self.assertEqual(x["winning_isolates"],0)
        self.assertEqual(x["good_components"],0)
        with self.assertRaises(AssertionError):
            topology(((1,2),(5,6)),((3,5),))

    def test_original_one_card_standard(self):
        caps={4:7,5:6,6:5}
        sizes={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
        for n in caps:
            physical=deal(n,Random(6200+n))
            self.assertEqual(tuple(map(len,physical)),sizes[n])
            self.assertEqual(Counter(v for h in physical for v in h),
                             Counter({r:3 for r in range(1,11)}))
            won,hist=play(physical,champion_standard(n),
                          Random(10006200+n),trace=True,cards_per_turn=1)
            self.assertTrue(won or len(hist)==caps[n])
            self.assertTrue(all(tuple(s for s,_v in moves)==tuple(range(n))
                                for _t,moves,_after in hist))
            self.assertTrue(len(hist)<=caps[n])

    def test_three_real_h597_archived_original_cases(self):
        with open("H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json",encoding="utf-8") as fh:
            frozen=json.load(fh)
        for players,key,seed in ((4,"four",20589340035),
                                  (5,"five",20589350057),
                                  (6,"six",20589360029)):
            case=next(c for c in frozen["results"][key]["cases"]
                      if c["seed"]==seed)
            got=physical_case(players,case)
            self.assertEqual(got["all_rows"],case["legal_joint_rows"])
            self.assertEqual(got["good_rows"],case["winning_joint_rows"])
            self.assertEqual(got["minimum_repair_distance"],case["min_distance"])
            self.assertEqual(got["winning_isolates"]>=0,True)
            self.assertEqual(2*got["winning_edges"]+
                             got["loss_boundary_edges"],
                             got["total_good_degree"])
            if players==5:
                self.assertEqual((got["all_rows"],got["good_rows"]),(32,1))
                self.assertEqual(got["winning_isolates"],1)

if __name__=="__main__":
    unittest.main()
