"""Independent exact enumeration and original-engine skeptical tests for H183."""
import unittest
from itertools import combinations
from random import Random
from game import deal
from h183_role_charter_standard import (HANDS, CHARTERS, MODES,
    exactly_one_count, global_fixed_optima, RoleCharter, cohort)


class H183Tests(unittest.TestCase):
    def test_global_fixed_optimum(self):
        for p, expected in ((4,2520),(5,2416),(6,2320)):
            best, solutions=global_fixed_optima(p)
            self.assertEqual(best,expected)
            self.assertIn(CHARTERS[p],solutions)
            self.assertEqual(len(solutions),2 if p==4 else p*(p-1)//2)

    def test_exact_4060_ownerships(self):
        for p,sizes in HANDS.items():
            owners=tuple(i for i,s in enumerate(sizes) for _ in range(s))
            for subset in ((),CHARTERS[p],tuple(range(p))):
                brute=sum(sum(i in subset for i in {owners[a],owners[b],owners[c]})==1
                          for a,b,c in combinations(range(30),3))
                self.assertEqual(brute,exactly_one_count(sizes,subset))

    def test_live_private_hand_and_first_claim_count(self):
        for p in (4,5,6):
            for mode in MODES:
                op=RoleCharter(p,mode)
                for seed in range(30):
                    hands=deal(p,Random(990010000+seed+p*1000))
                    observed=[]
                    for seat,hand in enumerate(hands):
                        action=op(tuple(hand),1,(),seat,Random(0))
                        self.assertIn(action,hand)
                        self.assertEqual(action,op(tuple(reversed(hand)),1,(),seat,Random(0)))
                        observed.append(action)
                    self.assertEqual(sum(x==1 for x in observed),
                       sum(1 for i in CHARTERS[p] if 1 in hands[i]))
                    public=((1,((0,1),(1,1)),1),)
                    if 'certificate' in mode:
                        for seat,hand in enumerate(hands):
                            if 1 in hand:
                                self.assertEqual(op(tuple(hand),1,public,seat,Random(0)),1)

    def test_invalid_and_original_engine_replay(self):
        with self.assertRaises(ValueError): RoleCharter(3,'fixed')
        with self.assertRaises(ValueError): RoleCharter(6,'unregistered')
        for p in (4,5,6):
            result=cohort(p,990020000+1000*p,2,audit=2)
            self.assertEqual(set(result),{'champion',*MODES})


if __name__=='__main__': unittest.main()
