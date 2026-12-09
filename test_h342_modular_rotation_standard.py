"""Independent H342 skeptic: cyclic group order, physical/public legality.

Does not reuse the 6 prospective source-validation seed ranges for tests.
"""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h342_modular_rotation_standard import (
    H342RotatingCertificate,owner_period,first_fatal_round,STARTS,N,CORRECTED,
    cohort,
)


class H342ModularSkepticalTests(unittest.TestCase):
    def test_exact_cyclic_group_theorem_and_new_steps(self):
        for players in (4,5,6):
            for step in range(-players,players+1):
                owners=[(r+step*r)%players for r in range(players)]
                self.assertEqual(len(set(owners)),owner_period(players,step))
        self.assertEqual({n:owner_period(n,1) for n in (4,5,6)},
                         {4:2,5:5,6:3})
        self.assertEqual({n:owner_period(n,CORRECTED[n])
                          for n in (4,5,6)},{4:4,5:5,6:6})
        self.assertEqual({n:owner_period(n,-1) for n in (4,5,6)},
                         {4:1,5:1,6:1})

    def test_original_private_only_and_independent_physical_replay(self):
        for players in (4,5,6):
            for mode in ("step1","coprime","lock"):
                rule=H342RotatingCertificate(players,mode)
                for ix in range(25):
                    seed=12600000000+1000*players+ix
                    physical=deal(players,Random(seed))
                    win,trace=play(physical,rule,Random(seed+10000000),
                                   cards_per_turn=1,trace=True)
                    self.assertEqual(independent_replay(physical,trace)>10,win)
                    self.assertLessEqual(len(trace),{4:7,5:6,6:5}[players])
                    if not win:self.assertEqual(
                        len(trace),{4:7,5:6,6:5}[players])
                    if players==4 and len(trace)==7:
                        self.assertEqual(tuple(s for s,_ in trace[6][1]),
                                         (0,1,2,3))
                    for r,(target,moves,after) in enumerate(trace[:2]):
                        spent=Counter(v for _a,actions,_b in trace[:r]
                                      for _seat,v in actions)[target]
                        if spent in (0,2):
                            self.assertLessEqual(sum(v==target for _,v in moves),1)
                    self.assertEqual(first_fatal_round(trace) is None,win)

    def test_public_irreversible_death_certificates(self):
        # One rank is physically exhausted, without having been counted.
        public=((1,((0,2),(1,2),(2,2),(3,8)),1),)
        r=first_fatal_round(public)
        self.assertEqual(r["cause"],"missing_rank")
        self.assertEqual(r["rank"],2)
        self.assertEqual(r["round"],1)
        # Immediate full victory must not be falsely certified as doomed.
        complete=((10,((0,10),(1,2),(2,3),(3,4)),11),)
        self.assertIsNone(first_fatal_round(complete))

    def test_registered_samples_and_invalid_modes(self):
        with self.assertRaises(ValueError):
            H342RotatingCertificate(3,"step1")
        with self.assertRaises(ValueError):
            H342RotatingCertificate(6,"made_up")
        for players in (4,5,6):
            for start in STARTS[players]:
                with self.assertRaises(ValueError):
                    cohort(players,start+1,2)
                with self.assertRaises(ValueError):
                    cohort(players,start,N+1)


if __name__=="__main__":
    unittest.main()
