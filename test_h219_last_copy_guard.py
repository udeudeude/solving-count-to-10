"""H219 skeptical no-leak, source-engine and resource-lock controls."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT
from h219_last_copy_guard import (STARTS,SIZES,LastCopyGuard,cohort,
                                   frozen_opening,guard_selection,physical_opening)


class H219Skeptic(unittest.TestCase):
    def test_public_sole_copy_and_only_protect_future(self):
        history=((1,((0,7),(1,7),(2,1),(3,4)),2),)
        self.assertEqual(guard_selection((7,1,10),2,history,7,"obsolete_only"),1)
        self.assertEqual(guard_selection((7,8,10),2,history,7,"obsolete_only"),7)
        self.assertEqual(guard_selection((7,8,10),2,history,7,"resource_reroute"),10)
        self.assertEqual(guard_selection((7,8,10),7,history,7,"resource_reroute"),7)
        self.assertEqual(guard_selection((7,8,10),2,(),7,"resource_reroute"),7)
        self.assertRaises(ValueError,guard_selection,(7,),2,history,6,"obsolete_only")

    def test_frozen_original_seats_and_no_future_posterior_reuse(self):
        self.assertEqual(STARTS[4],(1391400000,1392400000))
        self.assertEqual(STARTS[5],(1391500000,1392500000))
        self.assertEqual(STARTS[6],(1391600000,1392600000))
        self.assertEqual(type(frozen_opening(5)).__name__,"H188CountFive")
        for players in (4,5,6):
            self.assertEqual(tuple(map(len,deal(players,Random(12345)))),SIZES[players])
            for mode in ("obsolete_only","resource_reroute"):
                policy=LastCopyGuard(players,mode)
                self.assertRaises(ValueError,LastCopyGuard,players,"invalid")
                for k in range(5):
                    seed=1393600000+players*100+k
                    hands=deal(players,Random(seed))
                    possible,dead,prefix=physical_opening(players,hands,policy)
                    self.assertFalse(bool(possible) and bool(dead))
                    # Source simulator independently replays first CUT rounds.
                    won,trace=play(hands,policy,Random(0),trace=True,
                                   cards_per_turn=1)
                    self.assertEqual(prefix,trace[:len(prefix)])
                    self.assertEqual(independent_replay(hands,trace)>10,won)
                    for round_index,(_before,moves,_after) in enumerate(trace):
                        expected=tuple(seat for seat,h in enumerate(hands)
                                       if len(h)>round_index)
                        self.assertEqual(tuple(seat for seat,_value in moves),expected)
                    # The post-cut policy is deliberately a generic legal
                    # move, never a misconditioned champion posterior.
                    if len(trace)>CUT[players]:
                        self.assertTrue(len(prefix)<=CUT[players])

    def test_reject_nonfrozen_holdout_seeds(self):
        self.assertRaises(ValueError,cohort,5,1393600000,2)
        self.assertRaises(ValueError,cohort,6,STARTS[6][0],501)


if __name__=="__main__":
    unittest.main()
