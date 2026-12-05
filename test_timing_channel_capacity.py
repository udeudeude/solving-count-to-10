"""Skeptical one-card source-engine checks of retrospective timing capacity."""
from collections import Counter
from random import Random
import unittest

from game import deal,play
from final_round_reservation import independent_replay
from indistinguishable_terminal_worlds import (
    WITNESSES, physical_initial_hands, one_bit_signaling_policy)
from timing_channel_capacity import (candidates,swapped_run,reference,
                                     frozen_action_swap_trace)


class TimingCapacityTests(unittest.TestCase):
    def test_constructed_signaling_beacon_is_a_genuine_swap_window(self):
        for n in (5,6):
            policy=one_bit_signaling_policy(n)
            for world in WITNESSES[n]:
                hands=physical_initial_hands(n,world)
                old,trace=play(hands,policy,Random(10_000_017),True,1)
                self.assertTrue(old)
                self.assertEqual(independent_replay(hands,trace),11)
                potential, sites, example=candidates(hands,trace)
                self.assertGreater(potential["one_two_inventory_windows"],0)
                self.assertTrue(any((r,p)==(1,1) and {a,b}=={1,2}
                                    for r,p,a,b in sites))
                a,b=dict(trace[1][1])[1],dict(trace[2][1])[1]
                frozen=frozen_action_swap_trace(hands,trace,(1,1,a,b))
                self.assertEqual(frozen[-1][2],trace[-1][2])
                new,other=swapped_run(hands,policy,(1,1,a,b),17)
                self.assertEqual(other[1][0],trace[1][0])
                self.assertEqual(other[1][2],trace[1][2])
                self.assertEqual(other[2][1][1][1],a) # attributable seat one
                self.assertEqual(independent_replay(hands,other)>10,new)
                self.assertEqual(Counter(v for _,m,_ in trace[:30//n-2]
                                         for _,v in m),
                                 Counter(v for _,m,_ in other[:30//n-2]
                                         for _,v in m))
                # Different public symbol may change later prescribed actions.
                self.assertNotEqual(other,trace)

    def test_original_source_and_privacy_contract_all_counts(self):
        for players in (4,5,6):
            policy=reference(players)
            for seed in (7_563_141,7_563_142):
                hands=deal(players,Random(seed))
                won,trace=play(hands,policy,Random(seed+10_000_000),True,1)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                self.assertEqual(sum(map(len,hands)),30)
                potential,sites,_=candidates(hands,trace)
                self.assertLessEqual(len(sites),
                                     potential["any_obsolete_pair_windows"])
                for r,p,a,b in sites:
                    self.assertLess(a,trace[r][0])
                    self.assertLess(b,trace[r][0])
                    self.assertNotEqual(a,b)
                    self.assertLess(r+1,len(trace))
                    self.assertEqual(dict(trace[r][1])[p],a)
                    self.assertEqual(dict(trace[r+1][1])[p],b)
                if sites:
                    r,p,a,b=sites[0]
                    frozen=frozen_action_swap_trace(hands,trace,sites[0])
                    self.assertEqual(frozen[-1][2],trace[-1][2])
                    try:
                        new,other=swapped_run(hands,policy,sites[0],seed)
                    except AssertionError as exc:
                        self.assertTrue(any(word in str(exc).lower() for word in
                                            ('posterior','observed transcript impossible')))
                    else:
                        self.assertEqual(trace[:r],other[:r])
                        self.assertEqual(trace[r][2],other[r][2])
                        self.assertEqual(dict(other[r][1])[p],b)
                        self.assertEqual(dict(other[r+1][1])[p],a)
                        self.assertEqual(independent_replay(hands,other)>10,new)


if __name__=="__main__":
    unittest.main()
