"""Skeptical original-engine test of prospectively frozen FIVE/SIX programs."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h158_h159_independent import challenger,exact_paired_p,cohort
from h155_reserve_six import H155ReserveSix
from h156_reserve_five import H156ReserveFive
from standard_champions import champion_standard, pre_h156_five

class H158H159Skeptic(unittest.TestCase):
    def test_precommitted_only(self):
        self.assertEqual(challenger(5),H156ReserveFive("reserve_pair_crowded",5000,2))
        self.assertEqual(challenger(6),H155ReserveSix("reserve_pair_crowded",10000,2))
        with self.assertRaises(ValueError):challenger(4)
        with self.assertRaises(ValueError):cohort(4,0,10)
        self.assertEqual(exact_paired_p(0,0),1)
        self.assertEqual(exact_paired_p(4,0),.125)
    def test_legal_simultaneous_public_play(self):
        for n in (5,6):
            for seed in range(8):
                hands=deal(n,Random(945000000+n*10000+seed))
                for policy in ((pre_h156_five() if n==5 else champion_standard(6)),challenger(n)):
                    won,trace=play(hands,policy,Random(11),trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,trace)>10,won)
                    self.assertEqual(tuple(map(len,hands)),(30//n,)*n)
                    for r,(_t,moves,_a) in enumerate(trace):
                        self.assertEqual(tuple(p for p,_v in moves),
                                         tuple(range(n)))
if __name__=="__main__":
    unittest.main()
