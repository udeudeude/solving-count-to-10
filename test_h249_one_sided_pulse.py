"""H249: exhaustive own-hand safety, independent geometry and original games."""
import unittest
from itertools import combinations_with_replacement
from collections import Counter
from random import Random
from game import deal,play
from standard_champions import champion_standard
from h249_one_sided_pulse import (
    pulse_action,pulse_decode,policy_blind_exact,inspect,cohort,STARTS)

class H249Tests(unittest.TestCase):
    def test_all_bounded_private_hands(self):
        checked=0
        for size in (4,5,6,7):
            for own in combinations_with_replacement(range(1,11),size):
                c=Counter(own)
                if c[1]>2 or c[2]>2 or any(c[v]>3 for v in range(3,11)):
                    continue
                for t in (3,5,10):
                    for bit in (0,1):
                        for original in set(own):
                            action=pulse_action(own,t,original,bit)
                            self.assertIn(action,own)
                            self.assertEqual(pulse_decode(action,t),
                                             int(bool(bit and 1 in own)))
                            checked+=1
        self.assertGreater(checked,100000)
    def test_sharp_cost_and_no_cost(self):
        self.assertEqual(pulse_action((1,1,4,5),3,1,0),4)
        self.assertEqual(pulse_action((1,2,4,5),3,1,0),2)
        self.assertEqual(pulse_action((1,2,3,7),3,3,1),1)
        self.assertEqual(pulse_action((2,3,4,5),3,2,1),2)
        with self.assertRaises(ValueError):
            pulse_action((1,3,4,5),2,1,1)
    def test_all_three_exact_geometries(self):
        for players,n,m in ((4,26,7),(5,25,5),(6,24,4)):
            result=policy_blind_exact(players)
            self.assertEqual((result["slots"],result["sender_slots"]),(n,m))
            self.assertGreater(result["one_rate"],result["pair_rate"])
            self.assertGreater(result["ratio"],2)
    def test_original_full_games_and_seed_guard(self):
        for players in (4,5,6):
            for offset in range(3):
                seed=1751900000+players*1000+offset
                hands=deal(players,Random(seed))
                won,history=play(hands,champion_standard(players),
                                 Random(seed+10000000),cards_per_turn=1,trace=True)
                counts,_=inspect(players,hands,won,history)
                self.assertEqual(counts["games"],1)
                self.assertIn("champion_wins",counts)
            with self.assertRaises(ValueError):
                cohort(players,STARTS[players][0]+4,2)

if __name__=="__main__":
    unittest.main()
