"""Independent mathematical audit of H347 first-reveal risk frontier."""
import unittest
from math import comb
from h345_first_rank_occupancy_optimum import CAPS,DENOM,evaluate
from h347_first_rank_collision_frontier import EXPECTED,exact_frontier


class H347FrontierSkeptic(unittest.TestCase):
    def test_all_first_rank_frontiers_are_exact(self):
        for players,expected in EXPECTED.items():
            f=exact_frontier(players)
            self.assertEqual(
                tuple((r["collision_placements"],
                       r["counted_rank1_placements"]) for r in f),expected)
            self.assertTrue(all(
                r["three_copy_rank1_doom_placements"]==0 for r in f))
            self.assertTrue(all(
                (a["collision_placements"]<b["collision_placements"] and
                 a["counted_rank1_placements"]<b["counted_rank1_placements"])
                for a,b in zip(f,f[1:])))

    def test_equal_hand_sizes_have_exact_linear_marginal_risk_price(self):
        for n,delta_collision,delta_success in ((5,90,180),(6,50,150)):
            sizes=CAPS[n]
            nominate=0
            a=tuple(int(i==nominate) for i in range(n))
            b=list(a)
            old=evaluate(sizes,a,tuple(b))
            for seat in range(1,n):
                before=evaluate(sizes,a,tuple(b))
                b[seat]=1
                after=evaluate(sizes,a,tuple(b))
                self.assertEqual(after[0]-before[0],delta_success)
                self.assertEqual(after[1]-before[1],delta_collision)
                # Direct combinatorial calculation, not brute policy search.
                self.assertEqual(delta_collision,comb(sizes[seat],2)*sizes[0])
                self.assertEqual(
                    delta_success,
                    comb(sizes[seat],2)*(30-sizes[seat]-2*sizes[0]))
            self.assertEqual(evaluate(sizes,a,tuple(b))[0],
                             EXPECTED[n][-1][1])

    def test_four_short_seats_make_risk_tradeoff_nonuniform(self):
        sizes=CAPS[4]
        nom=0
        a=(1,0,0,0)
        base=evaluate(sizes,a,a)
        self.assertEqual(base[:2],(2646,0))
        for seat,expected_success,expected_collision in (
                (1,168,224),(2,147,168),(3,147,168)):
            b=list(a);b[seat]=1
            outcome=evaluate(sizes,a,tuple(b))
            self.assertEqual(outcome[0]-base[0],expected_success)
            self.assertEqual(outcome[1]-base[1],expected_collision)


if __name__=="__main__":
    unittest.main()
