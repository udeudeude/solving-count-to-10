"""Independent source and frozen policy skepticism for H221 holdout."""
import unittest
from random import Random
from game import deal,play
from h189_count_four import H189CountFour
from h220_coherent_guard_four import H220CoherentFour
from h221_four_holdout import SEEDS,COUNT,cohort
from final_round_reservation import independent_replay


class H221Skeptic(unittest.TestCase):
    def test_frozen_protocol(self):
        self.assertEqual(SEEDS,(1431400000,1432400000))
        self.assertEqual(COUNT,4000)
        self.assertRaises(ValueError,cohort,1411400000,2)
        self.assertRaises(ValueError,cohort,SEEDS[0],4001)
        self.assertEqual(H189CountFour().mode,"count_rotate_certificate")
        self.assertEqual(type(H220CoherentFour()).__name__,"H220CoherentFour")

    def test_original_simultaneous_attibuted_unequal_four(self):
        for k in range(10):
            seed=1433400000+k
            hands=deal(4,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            for rule in (H189CountFour(),H220CoherentFour()):
                won,trace=play(hands,rule,Random(seed+10000000),
                               cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                for rnd,(_t,moves,_a) in enumerate(trace):
                    self.assertEqual(tuple(s for s,_v in moves),
                                     (0,1,2,3) if rnd<7 else (0,1))


if __name__=="__main__":
    unittest.main()
