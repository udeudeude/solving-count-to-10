"""Independent skeptics for H589's exact postgame reachability oracle."""
import unittest
from itertools import product
from random import Random
from collections import Counter

from game import deal, play
from final_round_reservation import independent_replay
from h589_exact_private_failure_oracle import (
    advance, exact_suffix, brute_tiny, independent_witness
)


class H589OracleSkeptics(unittest.TestCase):
    def test_reproduce_exact_standard_original_rules(self):
        for players, sizes, limit in ((4,(8,8,7,7),7),
                                       (5,(6,)*5,6),(6,(5,)*6,5)):
            for seed in range(10):
                hands=deal(players,Random(20589900000+players*1000+seed))
                self.assertEqual(tuple(map(len,hands)),sizes)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won, history=play(hands,lambda hand,t,h,s,r:min(hand),trace=True)
                self.assertLessEqual(len(history),limit)
                self.assertEqual((independent_replay(hands,history)>10),won)
                if not won:
                    self.assertEqual(len(history),limit)

    def test_tiny_exhaustive_reference(self):
        # All 4^4 labelled two-person single-round states, each with
        # arbitrary duplicate cards. No Monte Carlo success claims.
        for values in product(range(1,5),repeat=4):
            hands=(values[:2],values[2:])
            for target in range(1,5):
                brute=brute_tiny(hands,target,1,4)
                actual=exact_suffix(hands,target,1,4) is not None
                self.assertEqual(actual,brute,(hands,target))

    def test_tiny_two_and_three_round_reference(self):
        rng=Random(20589912345)
        for players in (2,3,4):
            for rounds in (2,3):
                for _ in range(35):
                    hands=tuple(tuple(rng.randint(1,5) for i in range(rounds))
                                for s in range(players))
                    target=rng.randint(1,5)
                    brute=brute_tiny(hands,target,rounds,5)
                    rows=exact_suffix(hands,target,rounds,5)
                    self.assertEqual(rows is not None,brute,(hands,target,rounds))
                    if rows is not None:
                        t=target
                        for row in rows:
                            t=advance(t,row,5)
                        self.assertGreater(t,5)

    def test_missing_future_rank_is_impossible(self):
        self.assertIsNone(exact_suffix(((1,2),(1,3),(2,3)),1,2,4))

    def test_strict_original_four_rescue_prefix(self):
        original=deal(4,Random(20588641724))
        first=((10,9,8,10),(1,8,7,6))
        t=1
        prefix=[]
        for row in first:
            after=advance(t,row)
            prefix.append((t,tuple(enumerate(row)),after))
            t=after
        self.assertEqual(t,2)
        remaining=[list(h) for h in original]
        for row in first:
            for seat,v in enumerate(row):
                remaining[seat].remove(v)
        stats={}
        future=exact_suffix(remaining,t,5,statistics=stats)
        self.assertIsNotNone(future)
        replay=independent_witness(original,tuple(prefix),future)
        self.assertGreater(replay[-1][2],10)
        self.assertLessEqual(len(replay),7)


if __name__=="__main__":
    unittest.main()
