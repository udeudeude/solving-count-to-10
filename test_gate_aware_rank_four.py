"""Skeptical tests of exact gate-aware inverse-choice ranked decoder."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from gate_aware_rank_four import GateAwareRankedClock,policy
from selective_prefetch_standard import GATES


class GateRankTests(unittest.TestCase):
    def test_new_rank_inference_is_public_and_conditional(self):
        hist=((1,((0,2),(1,2),(2,3),(3,4)),1),
              (1,((0,5),(1,6),(2,2),(3,7)),1))
        # Earlier used two 2s. The seat2's second-round 2 could be
        # prefetch when current target has no prior 1s.
        always=GateAwareRankedClock(4,step=-1,horizon=1,
                                   reroute="all",accepted_target_counts=GATES["atleast1"])
        may=GateAwareRankedClock(4,step=-1,horizon=1,
                                reroute="all",accepted_target_counts=GATES["not1"])
        self.assertNotIn(8,may.public_absences(hist)[2])
        # The at-least-one gate is OFF when target 1 has never appeared,
        # so an ordinary non-owner 2 proves absence of seat2's 8.
        self.assertIn(8,always.public_absences(hist)[2])

    def test_gate_aware_physical_audit(self):
        for name in ("atleast1","only2","not1","only1"):
            p=policy(name)
            for seed in range(363400000,363401000):
                hands=deal(4,Random(seed))
                won,trace=play(hands,p,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                rem=[list(h) for h in hands]
                for rnd,(_target,moves,_after) in enumerate(trace):
                    for seat,value in moves:rem[seat].remove(value)
                    absences=p.base.baseline.public_absences(trace[:rnd+1])
                    for seat,h in enumerate(rem):
                        self.assertFalse(set(h)&absences[seat],(
                            name,seed,rnd,seat,h,absences[seat]))


if __name__=="__main__":
    unittest.main()
