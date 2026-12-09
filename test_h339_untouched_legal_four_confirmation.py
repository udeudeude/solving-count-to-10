"""Skeptical mechanics tests WITHOUT consuming reserved H339 holdout deals."""
import unittest
from random import Random
from game import deal
from h339_untouched_legal_four_confirmation import (
    play_pair,confirm,HOLDS,N,
)

class H339UntouchedConfirmationSkeptic(unittest.TestCase):
    def test_mechanics_on_other_seed_namespace_only(self):
        for seed in (9340000001,9340000002,9340000003):
            self.assertTrue(all(not (start<=seed<start+N) for start in HOLDS))
            cards=deal(4,Random(seed))
            result=play_pair(cards,seed)
            self.assertEqual(set(result),{"H220","H262"})
            for won,trace in result.values():
                self.assertLessEqual(len(trace),7)
                self.assertTrue(all(tuple(seat for seat,_ in moves)==
                                    (0,1,2,3) for _,moves,_ in trace))
            self.assertEqual(result["H220"][1][:5],
                             result["H262"][1][:5])

    def test_freeze_rejects_partial_or_other_seed(self):
        for start in HOLDS:
            with self.assertRaises(ValueError):
                confirm(start,4)
        with self.assertRaises(ValueError):
            confirm(9340000001,N)

if __name__=="__main__":unittest.main()
