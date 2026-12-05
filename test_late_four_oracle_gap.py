"""Independent exhaustive four-way late-round source-engine upper bound."""
import unittest
from itertools import product
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from late_four_oracle_gap import (
    omniscient_terminal_possible,terminal_world)
from late_four_specialist import reference_four
from dual_late_four import DualLateFour
from test_late_four_specialist import episode

class LateOracleTests(unittest.TestCase):
    def test_independent_physical_replay_of_all_terminal_choices(self):
        reference=reference_four()
        checked=0
        for seed in range(459400000,459400080):
            hands=deal(4,Random(seed))
            _,hist=play(hands,reference,
                        Random(seed+10_000_000),trace=True,cards_per_turn=1)
            if len(hist)<7 or hist[5][2]>10:continue
            current,target=terminal_world(hands,hist)
            good=set(omniscient_terminal_possible(hands,hist))
            for a,b in product((0,1),repeat=2):
                class FrozenPolicy:
                    def __call__(self,hand,target,history,player,rng):
                        if len(history)<6:
                            return dict(hist[len(history)][1])[player]
                        if len(history)==6:
                            return (
                                current[0][a],current[1][b],
                                current[2][0],current[3][0])[player]
                        return hand[0]
                won,trace=play(hands,FrozenPolicy(),
                               Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
                self.assertEqual(won,(a,b) in good,(seed,a,b))
                self.assertEqual(won,independent_replay(hands,trace)>10)
                self.assertEqual(hist[:6],trace[:6])
            checked+=1
            if checked>=10:break
        self.assertGreater(checked,0)

    def test_no_actual_strategy_exceeds_oracle(self):
        base=reference_four()
        improved=DualLateFour(base,1)
        cases=0
        for seed in range(459500000,459500150):
            hands=deal(4,Random(seed))
            old,h=play(hands,base,
                       Random(seed+10_000_000),trace=True,cards_per_turn=1)
            if len(h)<7 or h[5][2]>10:continue
            new,newhist=play(hands,improved,
                             Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
            self.assertEqual(h[:6],newhist[:6])
            possible=bool(omniscient_terminal_possible(hands,h))
            self.assertFalse(old and not possible)
            self.assertFalse(new and not possible)
            cases+=1
        self.assertGreater(cases,0)

if __name__=="__main__":
    unittest.main()
