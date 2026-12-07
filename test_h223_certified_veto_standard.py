"""H223 skeptic: independent theorem audit plus unchanged champion-opening replay."""
import unittest
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h223_exact_veto_audit import check
from h223_certified_veto_standard import (
    H223CertifiedTerminal, certified_doomed, frozen_champion, STARTS,
    SIZES, COUNT, cohort)


class H223Skeptic(unittest.TestCase):
    def test_exhaustive_independent_rank_math(self):
        # 23,760 capacity cases, 204,930 private-monopoly cases,
        # 18 sharp boundary witnesses; independently specified advance.
        check()

    def test_certificate_capacity_and_monopoly_are_distinct(self):
        cap_history=((1,((0,8),(1,8),(2,3),(3,3),(4,4),(5,4)),1),)
        self.assertEqual(certified_doomed((8,10),1,cap_history,8,6)[0],
                         "capacity")
        self.assertIsNone(certified_doomed((8,10),1,cap_history,10,6))
        # Historical public movements: two 4s and two 5s were used,
        # so the present (4,5) actor privately monopolizes the last 4.
        history=((1,((0,1),(1,5),(2,5),(3,4)),2),
                 (2,((0,2),(1,4),(2,7),(3,7)),3))
        self.assertEqual(certified_doomed((4,5),3,history,5,4)[0],
                         "monopoly")
        self.assertIsNone(certified_doomed((4,5),3,history,4,4))
        self.assertIsNone(certified_doomed((4,5),3,(),5,4))
        self.assertRaises(ValueError,certified_doomed,(4,5),3,history,6,4)

    def test_final_round_only_and_no_regressions(self):
        for p in (4,5,6):
            policy=H223CertifiedTerminal(p)
            old=frozen_champion(p)
            for k in range(12):
                seed=1533600000+p*100+k
                physical=deal(p,Random(seed))
                self.assertEqual(tuple(map(len,physical)),SIZES[p])
                a,ta=play(physical,old,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
                b,tb=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(physical,ta)>10,a)
                self.assertEqual(independent_replay(physical,tb)>10,b)
                self.assertFalse(a and not b)
                self.assertEqual(ta[:{4:6,5:4,6:3}[p]],
                                 tb[:{4:6,5:4,6:3}[p]])
                for name,tr in (("old",ta),("veto",tb)):
                    for rnd,(_before,moves,_after) in enumerate(tr):
                        active=tuple(s for s,h in enumerate(physical)
                                     if len(h)>rnd)
                        self.assertEqual(tuple(s for s,_value in moves),active)

    def test_frozen_count_and_seed_boundary(self):
        self.assertEqual(COUNT,500)
        self.assertEqual(set(STARTS),{4,5,6})
        self.assertRaises(ValueError,H223CertifiedTerminal,3)
        self.assertRaises(ValueError,cohort,6,1531600800,2)
        self.assertRaises(ValueError,cohort,5,STARTS[5][0],501)


if __name__=="__main__":
    unittest.main()
