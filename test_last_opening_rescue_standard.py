"""H96 skeptical verification uses original engine, not only the H96 oracle."""
import unittest
from itertools import product
from random import Random
from game import deal,play
from standard_champions import champion_standard
from terminal_cut_balance_standard import CUT_ROUNDS,state_from_prefix
from last_opening_rescue_standard import (
    evaluate_replacement,local_distance,cohort)


def independent_source_witness(initial, prefix, trial):
    """Offline omniscient witness, not a playable policy.

    Enumerate all terminal physical choices and replay from the original
    30-card deck through the independent source game.play validator.
    """
    n=len(initial)
    cut=len(prefix)
    remaining=[list(h) for h in initial]
    for _t,moves,_a in prefix:
        for p,v in moves:
            remaining[p].remove(v)
    for p,v in enumerate(trial):
        remaining[p].remove(v)
    rest=tuple(tuple(h) for h in remaining)
    for bits in product(*(range(len(h)) for h in rest)):
        first=tuple(rest[p][bits[p]] for p in range(n))
        final={p:next((v for i,v in enumerate(rest[p])
                       if i!=bits[p]),None) for p in range(n)}
        script={r:{p:v for p,v in moves}
                for r,(_t,moves,_a) in enumerate(prefix)}
        script[cut]={p:v for p,v in enumerate(trial)}
        script[cut+1]={p:v for p,v in enumerate(first)}
        script[cut+2]={p:v for p,v in final.items() if v is not None}
        def scripted(hand,target,history,seat,rng):
            return script[len(history)][seat]
        if play(initial,scripted,Random(17),cards_per_turn=1):
            return True
    return False


class H96Tests(unittest.TestCase):
    def test_rejects_impossible_moves_and_radius(self):
        with self.assertRaises(ValueError):
            evaluate_replacement(((1,2),(2,3)),1,(9,2))
        with self.assertRaises(ValueError):
            local_distance(((1,2),(2,3)),1,(1,2),radius=3)

    def test_real_source_counterfactuals(self):
        for players in (4,5,6):
            tested=0
            for seed in range(617000000+players*1000,
                              617000000+players*1000+9):
                hands=deal(players,Random(seed))
                won,trace=play(hands,champion_standard(players),
                               Random(seed+10_000_000),trace=True,
                               cards_per_turn=1)
                cut=CUT_ROUNDS[players]
                if len(trace)<cut:
                    self.assertTrue(won)
                    continue
                before,target=state_from_prefix(hands,trace[:cut-1])
                old=tuple(v for _p,v in trace[cut-1][1])
                self.assertEqual(evaluate_replacement(before,target,old),
                    independent_source_witness(hands,trace[:cut-1],old))
                if not evaluate_replacement(before,target,old):
                    distance,edits,_=local_distance(before,target,old)
                    if distance in (1,2):
                        trial=list(old)
                        for p,v in edits:trial[p]=v
                        self.assertTrue(independent_source_witness(
                            hands,trace[:cut-1],trial))
                tested+=1
            self.assertGreater(tested,0)

    def test_small_cohort_invariants(self):
        for players in (4,5,6):
            stats,causes,witness=cohort(players,618000000+players*1000,
                                       8,audit=8)
            self.assertEqual(stats["deals"],8)
            self.assertEqual(stats["champion_wins"]+stats["losses"],8)


if __name__=="__main__":
    unittest.main()
