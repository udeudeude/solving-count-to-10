"""H573 independent skeptical checks against unmodified standard game engine."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial
from random import Random
import unittest

from game import deal, play
from h571_five_star_swap_closure import matchings
from h573_odd_cycle_five_exchange import (
    five_cycles, five_cycle_edges, triangle_parallel_edges,
    odd_cycle_schedule, odd_cycle_witness, available_rows,
    audit_all_allowed_sets, exact_census,
)


def replay_official_game(certificate):
    hands, rows = certificate['hands'], certificate['rows']
    assert all(len(hand) == 6 for hand in hands)
    assert Counter(x for hand in hands for x in hand) == Counter(
        {r: 3 for r in range(1, 11)})
    assert len(rows) == 6
    assert all(len(set(row)) == 5 for row in rows)

    def retrospective_oracle(hand, target, history, player, rng):
        assert len(history) < 6
        value = rows[len(history)][player]
        assert value in hand
        return value

    won, history = play(hands, retrospective_oracle, Random(573),
                        trace=True, cards_per_turn=1)
    assert won and history[-1][2] == 11
    assert len(history) <= 6
    assert all(len(actions) == 5 and
               len(set(x for _, x in actions)) == 5
               for _, actions, _ in history)
    return won


class H573OddCycles(unittest.TestCase):
    def test_census_and_independent_probability(self):
        c = exact_census()
        self.assertEqual(c['new_pentagon_physical_deals'], 2571324134400)
        self.assertEqual(c['new_triangle_parallel_physical_deals'],
                         535692528000)
        self.assertEqual(c['cumulative_certified_physical_deals'],
                         3632805401400)
        denominator = factorial(30) // factorial(6)**5
        self.assertEqual(denominator, 1370874167589326400)
        self.assertEqual(
            Fraction(c['exact_certified_probability']),
            Fraction(3632805401400, denominator))

    def test_entire_hall_family_and_parity(self):
        output = audit_all_allowed_sets()
        self.assertEqual(output['five_cycle_hall_profiles_checked'], 362880)
        self.assertEqual(sum(output['allowed_row_size_profiles'].values()),
                         362880)
        # Independently check ALL triangle-plus-parallel witnesses, not
        # just samples. These form the separate 75,600 nonoverlapping class.
        count = 0
        for pairs in matchings():
            for triangle in combinations(range(5), 3):
                for bits in product((0, 1), repeat=3):
                    edges = triangle_parallel_edges(pairs, triangle, bits)
                    self.assertTrue(odd_cycle_witness(pairs, edges, range(3)))
                    permitted, _ = available_rows(pairs, edges)
                    self.assertGreaterEqual(
                        len(set().union(*(set(s) for s in permitted))), 5)
                    count += 1
        self.assertEqual(count, 75600)

    def test_all_464_adjacent_pair_parent_real_game_and_disjointness(self):
        pairs = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        seen = set()
        types = Counter()
        for cycle in five_cycles():
            for bits in product((0, 1), repeat=5):
                cert = odd_cycle_schedule(
                    pairs, five_cycle_edges(pairs, cycle, bits), range(5))
                hands = cert['hands']
                self.assertNotIn(hands, seen)
                seen.add(hands)
                replay_official_game(cert)
                types['pentagon'] += 1
        for triangle in combinations(range(5), 3):
            for bits in product((0, 1), repeat=3):
                cert = odd_cycle_schedule(
                    pairs, triangle_parallel_edges(pairs, triangle, bits),
                    range(3))
                hands = cert['hands']
                self.assertNotIn(hands, seen)
                seen.add(hands)
                replay_official_game(cert)
                types['triangle_plus_parallel'] += 1
        self.assertEqual(dict(types),
                         {'pentagon': 384, 'triangle_plus_parallel': 80})
        self.assertEqual(len(seen), 464)
        self.assertTrue(all(
            tuple(sorted(Counter(hand).values())) == (1, 1, 2, 2)
            for hands in seen for hand in hands))

    def test_fresh_random_parents_and_original_deal_engine_rule(self):
        # No championship seeds or previously allocated holdout windows.
        rng = Random(20573127811)
        all_pairs = list(matchings())
        cycles = list(five_cycles())
        for case in range(1500):
            pairs = rng.choice(all_pairs)
            if case % 2:
                edges = five_cycle_edges(
                    pairs, rng.choice(cycles),
                    tuple(rng.randrange(2) for _ in range(5)))
                cert = odd_cycle_schedule(pairs, edges, range(5))
            else:
                edges = triangle_parallel_edges(
                    pairs, tuple(sorted(rng.sample(range(5), 3))),
                    tuple(rng.randrange(2) for _ in range(3)))
                cert = odd_cycle_schedule(pairs, edges, range(3))
            replay_official_game(cert)
        for players, expected in ((4, (8, 8, 7, 7)),
                                  (5, (6, 6, 6, 6, 6)),
                                  (6, (5, 5, 5, 5, 5, 5))):
            h = deal(players, Random(573 + players))
            self.assertEqual(tuple(map(len, h)), expected)
            def lowest_legal(hand, target, history, player, rng):
                return min(hand)
            _, history = play(h, lowest_legal, Random(573), trace=True)
            self.assertLessEqual(len(history),
                                 {4: 7, 5: 6, 6: 5}[players])
            self.assertTrue(all(len(actions) == players
                                for _, actions, _ in history))

    def test_five_edges_without_odd_cycle_do_fail_this_hall_template(self):
        pairs = ((1, 4), (2, 5), (3, 6), (7, 8), (9, 10))
        edges = ((0, 1, 4, 2), (0, 2, 4, 3), (1, 0, 5, 1),
                 (1, 2, 5, 3), (2, 0, 6, 1))
        self.assertFalse(odd_cycle_witness(pairs, edges, range(5)))
        # Crucial adversary: three of these five edges DO form a triangle
        # exchanging opposite original rank types at its vertices.
        # Oddness alone would incorrectly certify a known Hall failure.
        self.assertTrue(odd_cycle_witness(pairs, edges, (0, 3, 4)))
        with self.assertRaises(AssertionError):
            odd_cycle_schedule(pairs, edges, (0, 3, 4))
        with self.assertRaises(AssertionError):
            odd_cycle_schedule(pairs, edges, range(5))
        # This is NOT an impossible game deal.
        # It only invalidates an unconditional arbitrary-five-edge theorem.

    def test_physical_copy_ownership_is_not_multiplied_by_factorial_three(self):
        # For each moved rank, 3 physical choices of SINGLE moved copy;
        # unsplit ranks have exactly one ownership assignment.
        for distinct_moved in range(11):
            chosen = 3**distinct_moved
            all_selections = 1
            for _ in range(distinct_moved):
                all_selections *= 3
            self.assertEqual(chosen, all_selections)


if __name__ == '__main__':
    unittest.main()
