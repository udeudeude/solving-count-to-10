"""H256 skeptical checks: independent terminal combinatorics and original engine."""
import unittest
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h256_terminal_ten_public_lottery import (
    CAPACITY, CUT, DRAW, GAMES, STARTS, H256LastTenLottery, cohort,
    exact_geometry, paired_exact_p, public_lottery, rank_ten_decision)


def independent_terminal_success(n, allocation, chosen):
    capacities = CAPACITY[n]
    remaining = list(allocation)
    played = 0
    for s, m in enumerate(allocation):
        if not m:
            continue
        if m == 2 or capacities[s] == 1 or s in chosen:
            remaining[s] -= 1
            played += 1
    return played == 1 or (
        played != 1 and sum(remaining) == 1)


class H256Tests(unittest.TestCase):
    def test_exhaustive_frozen_geometric_minimax(self):
        expected = {4: Fraction(1), 5: Fraction(9, 10),
                    6: Fraction(9, 10)}
        for n in (4,5,6):
            result = exact_geometry(n,3)
            self.assertEqual(result["minimum"],expected[n])
            allocations = [
                a for a in product(*(range(cap+1) for cap in CAPACITY[n]))
                if sum(a)==3]
            subsets = tuple(combinations(range(n),DRAW[n]))
            for allocation in allocations:
                successes = sum(independent_terminal_success(n,allocation,s)
                                for s in subsets)
                self.assertEqual(Fraction(successes,len(subsets)),
                                 result["by_allocation"][allocation])
            for allocation in allocations:
                if n==4:
                    self.assertTrue(independent_terminal_success(n,allocation,()))
        for n in (4,5,6):
            self.assertEqual(exact_geometry(n,1)["minimum"],1)
        # FIVE/SIX: with two copies on separate seats, a two-round
        # final-target win requires exactly one first-round claimant.
        self.assertEqual(exact_geometry(5,2)["minimum"],Fraction(3,5))
        self.assertEqual(exact_geometry(6,2)["minimum"],Fraction(3,5))

    def test_only_own_cards_public_selection_and_forced_actions(self):
        self.assertEqual(rank_ten_decision((10,10),0,6,(2,3,4)),10)
        self.assertEqual(rank_ten_decision((10,7),0,6,(2,3,4)),7)
        self.assertEqual(rank_ten_decision((10,7),2,6,(2,3,4)),10)
        self.assertEqual(rank_ten_decision((10,),3,4,()),10)
        for n in (4,5,6):
            subset=public_lottery(n,10000+n)
            self.assertEqual(len(subset),DRAW[n])
            self.assertEqual(subset,public_lottery(n,10000+n))
            with self.assertRaises(ValueError):
                H256LastTenLottery(n,(-1,),base_policy=lambda *x:1)

    def test_unmodified_prefix_stays_identical_and_replay_is_independent(self):
        for n in (4,5,6):
            for seed in range(1773500000+n*100,1773500000+n*100+3):
                original=deal(n,Random(seed))
                chosen=public_lottery(n,seed+8_000_000_000)
                baseline,history=play(original,champion_standard(n),
                                      Random(seed+10_000_000),trace=True,
                                      cards_per_turn=1)
                candidate,trace=play(original,H256LastTenLottery(n,chosen),
                                     Random(seed+10_000_000),trace=True,
                                     cards_per_turn=1)
                self.assertEqual(history[:CUT[n]],trace[:CUT[n]])
                self.assertEqual(independent_replay(original,history)>10,baseline)
                self.assertEqual(independent_replay(original,trace)>10,candidate)
                for r,(_,actions,_) in enumerate(trace):
                    self.assertEqual(tuple(p for p,_ in actions),
                                     tuple(p for p,h in enumerate(original)
                                           if len(h)>r))
                if n==4:
                    self.assertEqual(tuple(map(len,original)),(8,8,7,7))

    def test_seed_guard_and_exact_p(self):
        self.assertEqual(paired_exact_p(0,0),1)
        self.assertEqual(paired_exact_p(6,0),Fraction(1,32))
        for n in (4,5,6):
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0]+1,2)
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0],GAMES[n]+1)
        with self.assertRaises(ValueError):
            exact_geometry(3)
        with self.assertRaises(ValueError):
            H256LastTenLottery(5,(0,0))

if __name__=="__main__":
    unittest.main()
