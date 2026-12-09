"""Independent skeptical tests of H350 two-rank physical-count proof."""
import unittest
from collections import Counter
from random import Random
from h350_joint_nominee_geometry import (
    CAPACITIES, TOTAL, SPARSE_CHARTS, audit_sparse_charts,
    physical_worlds, exact_joint, all_candidates, report)
from game import deal


class H350Skeptic(unittest.TestCase):
    def test_all_worlds_are_physical_and_preserve_multinomial_mass(self):
        self.assertEqual(TOTAL,11_875_500)
        for caps in CAPACITIES.values():
            worlds=physical_worlds(caps)
            self.assertEqual(sum(w for _a,_b,w in worlds),TOTAL)
            for ones,twos,weight in worlds:
                self.assertGreater(weight,0)
                self.assertEqual(sum(ones),3)
                self.assertEqual(sum(twos),3)
                self.assertTrue(all(a+b<=c for a,b,c in
                                    zip(ones,twos,caps)))

    def test_exact_cross_variant_rank2_nominee_paradox(self):
        expected={4:(6285300,6145300),
                  5:(5353640,5346440),
                  6:(4449000,4644750)}
        for players,(one,two) in expected.items():
            ranked=all_candidates(players)
            self.assertEqual(max(d["both_unique"]
                                 for noms,d in ranked if len(noms)==1),one)
            self.assertEqual(max(d["both_unique"]
                                 for noms,d in ranked if len(noms)==2),two)
            self.assertEqual(exact_joint(players,0,(1,))["both_unique"],one)
        self.assertGreater(expected[4][0],expected[4][1])
        self.assertGreater(expected[5][0],expected[5][1])
        self.assertLess(expected[6][0],expected[6][1])

    def test_original_six_sparse_rank2_nominee_huge_collision_saving(self):
        one=exact_joint(6,0,(1,))
        two=exact_joint(6,0,(1,4))
        self.assertEqual(one["both_unique"],4_449_000)
        self.assertEqual(two["both_unique"],4_644_750)
        self.assertEqual(one["rank2_double"],637_000)
        self.assertEqual(two["rank2_double"],2_594_500)
        self.assertEqual(one["rank1_unique"],7_488_000)
        self.assertEqual(two["rank1_unique"],7_488_000)
        self.assertEqual(one["rank2_triple"],0)
        self.assertEqual(two["rank2_triple"],0)
        self.assertLess(one["rank2_double_after_rank1_unique"],
                        two["rank2_double_after_rank1_unique"])

    def test_independent_original_deck_shuffle_agrees_with_exact_mass(self):
        for players in (4,5,6):
            for nominees in ((1,),(1,2)):
                theory=exact_joint(players,0,nominees)
                counted=Counter()
                for offset in range(2000):
                    hands=deal(players,Random(50_000_000+players*100_000+offset))
                    one=[h.count(1)>=2 or (h.count(1)==1 and seat==0)
                         for seat,h in enumerate(hands)]
                    n1=sum(one)
                    n2=sum(not one[seat] and (
                        h.count(2)>=2 or (h.count(2)==1 and seat in nominees))
                        for seat,h in enumerate(hands))
                    counted["both"]+=int(n1==1 and n2==1)
                    counted["r2double"]+=int(n2==2)
                self.assertLess(abs(counted["both"]/2000-
                                    theory["both_unique"]/TOTAL),0.045)
                self.assertLess(abs(counted["r2double"]/2000-
                                    theory["rank2_double"]/TOTAL),0.045)

    def test_all_original_private_hands_have_sparse_certified_move(self):
        exact=audit_sparse_charts()
        self.assertEqual(tuple(exact[n]["protected_ranks"]
                               for n in (4,5,6)),(10,7,5))
        self.assertEqual(tuple(exact[n]["original_own_hands_exhausted"]
                               for n in (4,5,6)),(52890,22275,11412))
        self.assertEqual(SPARSE_CHARTS[6][1],(1,))
        # Necessary H349 budget obstruction: FIVE cannot keep rank 8
        # protected with just one nominee apiece for ranks 1 and 2.
        self.assertGreater(5*(8-6+1),2+2*(8-2))

    def test_invalid_inputs_and_reporting(self):
        for args in ((6,6,(1,)),(6,0,(1,1)),
                     (4,0,(1,2,3)),(3,0,())):
            with self.assertRaises(ValueError):
                exact_joint(*args)
        self.assertEqual(report()["6"]["1"]["best"]["both_unique"],4_449_000)


if __name__=="__main__":
    unittest.main()
