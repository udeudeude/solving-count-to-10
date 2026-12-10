"""SIX cap-only altered ending: no model transfer/hidden-hand leaks."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h405_six_capped_posterior_fallback import H405Six,STARTS,GAMES,MODES,cohort
from h196_bidirectional_six import H196BidirectionalSix

class H405Tests(unittest.TestCase):
    def test_private_public_only_and_disjoint(self):
        self.assertEqual((STARTS,GAMES),((20404700000,20404710000),300))
        self.assertEqual(len(MODES),4)
        with self.assertRaises(ValueError):H405Six("omniscient")
        with self.assertRaises(ValueError):cohort(20404400000,2,0)
        with self.assertRaises(ValueError):cohort(STARTS[0],301,0)

    def test_single_card_physical_six_replay(self):
        for seed in (20404790000,20404790001,20404790002):
            hands=deal(6,Random(seed))
            base,record=play(hands,H196BidirectionalSix(),
                             Random(seed+10000000),cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,record)>10,base)
            for mode in MODES:
                won,trace=play(hands,H405Six(mode),
                               Random(seed+10000000),cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                self.assertEqual(trace[:3],record[:3])
                self.assertTrue(won or len(trace)==5)

if __name__=="__main__":unittest.main()
