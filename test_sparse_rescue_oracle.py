"""Independent exact full-control parity for sparse rescue diagnostics."""
import unittest
from random import Random
from game import deal,play
from sparse_rescue_oracle import minimum_edits
from seat_control_oracle import (
    OPENING_ROUNDS,minimum_control,opening_policy,
)

class SparseRescueTests(unittest.TestCase):
    def test_sparse_is_stronger_than_public_fixed_role_oracle(self):
        for players in (4,5,6):
            rounds=OPENING_ROUNDS[players]
            maxchanges=2 if players==4 else players
            for seed in range(92300000,92300120):
                hands=deal(players,Random(seed))
                base=opening_policy(players)
                won,hist=play(hands,base,trace=True,cards_per_turn=1)
                if won and len(hist)<=rounds:
                    continue
                self.assertGreater(len(hist),rounds)
                sparse=minimum_edits(hands,base,hist[:rounds],players)
                fixed=minimum_control(hands,base,hist[:rounds],players)
                self.assertEqual(sparse==0,bool(won))
                self.assertEqual(sparse<=maxchanges,fixed<=maxchanges)
                self.assertLessEqual(sparse,fixed,
                                     (players,seed,sparse,fixed))

if __name__=="__main__":
    unittest.main()
