"""Independent original-engine H157 skeptical confirmation."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h154_reserve_four import H154ReserveFour
from h157_holdout_four import exact_paired_p,cohort
from standard_champions import champion_standard
class H157Skeptic(unittest.TestCase):
    def test_exact_binomial(self):
        self.assertEqual(exact_paired_p(0,0),1)
        self.assertEqual(exact_paired_p(3,0),.25)
        self.assertEqual(exact_paired_p(2,2),1)
    def test_original_rules_and_private_only_strategy(self):
        for seed in range(8):
            hands=deal(4,Random(942400000+seed))
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            for policy in (champion_standard(4),H154ReserveFour("reserve_triple_near",2)):
                won,trace=play(hands,policy,Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                for r,(_t,moves,_a) in enumerate(trace):
                    self.assertEqual(tuple(p for p,_v in moves),
                        (0,1,2,3) if r<7 else (0,1))
        with self.assertRaises(ValueError):cohort(0,1)
        with self.assertRaises(ValueError):H154ReserveFour("other")
if __name__=="__main__":unittest.main()
