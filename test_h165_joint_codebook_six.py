"""Independent H165 checks: exact two-seat deviation versus original one-card engine."""
import unittest
from itertools import product
from random import Random
from game import deal, play
from h165_joint_codebook_six import (
    CAP, H165JointSix, choose_pair, joint_escape_plan, paired)
from h122_physical_posterior_six import CorrectedTeamSix
from h150_fanout_prefix_ceiling import opening_only
from standard_champions import champion_standard


class H165SkepticalTests(unittest.TestCase):
    def test_pairwise_synergy_identity_exhaustive(self):
        # Exhaust EVERY Boolean payoff function on two and three seat bits.
        for seats in (2, 3):
            for mask in range(1 << (1 << seats)):
                values = {bits:(mask >> index)&1 for index,bits in
                          enumerate(product((0,1),repeat=seats))}
                zero = (0,)*seats
                baseline = values[zero]
                singles = {}
                for i in range(seats):
                    flip = tuple(int(j==i) for j in range(seats))
                    singles[(i,(i+1,i+4))] = values[flip]-baseline
                synergies = {}
                keys = sorted(singles)
                for i in range(seats):
                    for j in range(i+1,seats):
                        flips = tuple(int(k in (i,j)) for k in range(seats))
                        a,b=keys[i],keys[j]
                        synergies[(a,b)] = (values[flips]-baseline-
                                             singles[a]-singles[b])
                flip,gain,strict = choose_pair(singles,synergies)
                expected = max([0]+[
                    values[tuple(int(k in (i,j)) for k in range(seats))]-baseline
                    for i in range(seats) for j in range(i+1,seats)])
                self.assertEqual(gain,expected)
                self.assertGreaterEqual(strict,0)
                self.assertEqual(bool(flip),gain>0)

    def test_synthetic_strict_coordination_trap(self):
        # Neither agent can improve alone, but together they can.
        a=(0,(1,2)); b=(1,(3,4))
        self.assertEqual(choose_pair({a:-2,b:-1},{(a,b):4}),
                         ((a,b),1,1))
        self.assertEqual(choose_pair({a:0,b:0},{(a,b):1}),
                         ((a,b),1,1))
        self.assertEqual(choose_pair({a:-2,b:-1},{(a,b):0}),
                         (None,0,0))

    def test_matched_original_engine_six_and_public_plan(self):
        old = CorrectedTeamSix(CAP,False,2)
        new = H165JointSix()
        comparable = 0
        for seed in range(959600000,959600016):
            original = deal(6,Random(seed))
            self.assertEqual(tuple(map(len,original)),(5,)*6)
            a,trace_a=play(original,old,trace=True,cards_per_turn=1)
            b,trace_b=play(original,new,trace=True,cards_per_turn=1)
            self.assertEqual(trace_a[:3],trace_b[:3])
            target,history,residual=opening_only(original,6,old)
            self.assertEqual(history,trace_a[:len(history)])
            if len(history)!=3 or target>10: continue
            tables,mass,stats=joint_escape_plan(history)
            if tables:
                comparable+=1
                self.assertGreater(mass,0)
                self.assertGreaterEqual(stats["score_new"],stats["score_old"])
                self.assertEqual(stats["gain"],
                                 stats["score_new"]-stats["score_old"])
                for seat,hand in enumerate(residual):
                    pair=tuple(sorted(hand))
                    self.assertIn(pair,tables[seat])
                    self.assertIn(tables[seat][pair],pair)
        self.assertGreater(comparable,0)

    def test_base_one_card_engine_four_five_six(self):
        for players, sizes in [(4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)]:
            hands=deal(players,Random(2026165+players))
            self.assertEqual(tuple(map(len,hands)),sizes)
            won,trace=play(hands,champion_standard(players),
                           trace=True,cards_per_turn=1)
            self.assertIsInstance(won,bool)
            self.assertTrue(all(
                tuple(p for p,_ in moves)==tuple(
                    i for i,hand in enumerate(hands) if len(hand)>round_index)
                for round_index,(_,moves,_) in enumerate(trace)))

    def test_paired_math(self):
        self.assertEqual(paired([0,1,0,1],[1,1,0,0])[:3],(1,1,0))
        with self.assertRaises(ValueError):
            paired([1],[1,1])


if __name__ == "__main__":
    unittest.main()
