"""Independent verification of minimum changed-seat terminal rescue geometry."""
import unittest
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import advance, independent_replay
from terminal_ceiling_standard import physical_two_card_state
from terminal_regret_geometry import rescue_geometry
from policy_conditioned_posterior import ConditionedFifth, actual_shield
from conditioned_spare_six import ConditionedSpareSix


def literal_minimum(residual,target,actual):
    possible=[]
    for bits in product((0,1),repeat=len(residual)):
        first=[residual[p][bits[p]] for p in range(len(residual))]
        after=advance(target,first)
        second=[residual[p][1-bits[p]] for p in range(len(residual))]
        if after>10 or advance(after,second)>10:
            moved=tuple(p for p in range(len(residual)) if first[p]!=actual[p])
            possible.append(moved)
    if not possible:
        return None,(),0
    minimum=min(len(s) for s in possible)
    return minimum,tuple(s for s in possible if len(s)==minimum),len(possible)


class TerminalRegretGeometryTests(unittest.TestCase):
    def test_explicit_duplicate_cards_are_not_action_flips(self):
        residual=((1,1),(2,2),(3,3),(4,4),(5,5))
        self.assertEqual(rescue_geometry(residual,6,(1,2,3,4,5)),
                         (None,(),0))
        with self.assertRaises(ValueError):
            rescue_geometry(residual,6,(9,2,3,4,5))

    def test_independent_literal_count_and_full_source_engine(self):
        for players in (5,6):
            base=actual_shield(players)
            policy=ConditionedFifth(base) if players==5 else ConditionedSpareSix(base,"high")
            seen=0
            for seed in range(498000000+players*100,498000100+players*100):
                physical=deal(players,Random(seed))
                win,trace=play(physical,policy,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(physical,trace)>10),win)
                cutoff=30//players-2
                if len(trace)<=cutoff:
                    continue
                residual,target=physical_two_card_state(physical,trace[:cutoff])
                actual=tuple(v for _p,v in trace[cutoff][1])
                a=rescue_geometry(residual,target,actual)
                b=literal_minimum(residual,target,actual)
                self.assertEqual(a,b)
                if win:
                    self.assertEqual(a[0],0)
                elif a[0] is not None:
                    self.assertGreater(a[0],0)
                seen+=1
                if seen>=8:break
            self.assertEqual(seen,8)


if __name__=="__main__":
    unittest.main()
