"""Independent exact-marginal check for five-player common public posterior.

The public *joint* posterior enumerator must agree, after conditioning on
one observed private pair, with the separately implemented private exact
posterior. Compare all action scores and the normalization constants,
including the combinatorial factor for assigning that private pair.
"""
import unittest
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from five_exact import five_champion, five_scores
from joint_five import public_worlds


class IndependentMarginalTests(unittest.TestCase):
    def test_joint_public_scores_equal_private_exact_scores(self):
        base = five_champion()
        checked = 0
        for seed in range(95000000, 95000020):
            hands = deal(5, Random(seed))
            _, hist = play(hands, base, trace=True)
            if len(hist) <= 4:
                continue
            public = hist[:4]
            t = public[-1][2]
            used = Counter(v for _, moves, _ in public for _,v in moves)
            if any(used[v] == 3 for v in range(t, 11)):
                continue
            surviving = [list(h) for h in hands]
            for _, moves, _ in public:
                for p,v in moves:
                    surviving[p].remove(v)
            seats, worlds, norm = public_worlds(public, "target")
            actual = tuple(sorted(surviving[seats[0]]))
            if actual[0] == actual[1]:
                continue
            other = seats[1]
            s = [0,0,0]
            for h0,h1,weight,payoffs in worlds:
                if h0 != actual:
                    continue
                pos = h1.index(base(h1,t,public,other,Random(0)))
                s[0] += payoffs[pos]
                s[1] += payoffs[2+pos]
                s[2] += weight
            a,b,n = five_scores(base, actual,t,public,seats[0])
            left = [3-used[v] for v in range(1,11)]
            factor = 1
            for v,qty in Counter(actual).items():
                factor *= comb(left[v-1],qty)
            self.assertEqual(tuple(s),(factor*a,factor*b,factor*n),
                             (seed,seats,actual))
            checked += 1
        self.assertGreater(checked,3)


if __name__=="__main__":
    unittest.main()
