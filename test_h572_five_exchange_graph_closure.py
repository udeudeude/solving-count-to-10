"""H572 skeptical physical original game and reverse ownership-count validation."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random
import unittest

from game import play
from h572_five_exchange_graph_closure import (
    graph_schedule, motif_edges, motif_graphs, class_census,
    development_census,
)


def check_real_original_game(cert):
    hands, rows = cert['hands'], cert['rows']
    assert len(hands) == 5 and tuple(map(len, hands)) == (6,) * 5
    assert Counter(v for hand in hands for v in hand) == Counter(
        {rank: 3 for rank in range(1, 11)})
    assert len(rows) == 6
    assert len(set(cert['exchange_rows'])) == len(cert['exchange_rows'])

    def fixed_oracle(hand, target, history, seat, rng):
        return rows[len(history)][seat]

    victory, history = play(hands, fixed_oracle, Random(571572),
                            trace=True, cards_per_turn=1)
    assert victory and 1 <= len(history) <= 6
    assert all(len(set(v for _, v in choices)) == 5
               for _, choices, _ in history)
    assert history[-1][2] == 11
    return victory


class H572GraphExchanges(unittest.TestCase):
    def test_exact_disjoint_rank_and_physical_census(self):
        c = class_census()
        self.assertEqual(c['new_exchange_graph_winnable_deals'], 264539520000)
        self.assertEqual(c['new_total_proved_physical_deals'], 525788739000)
        self.assertEqual(c['exact_original_deal_probability'],
                         '4636585/12088837456696')
        self.assertEqual(Fraction(c['exact_original_deal_probability']),
                         Fraction(525788739000, 1370874167589326400))
        self.assertEqual([c['classes'][k]['rank_hand_matrices'] for k
                          in ('triangle', 'path4', 'cycle4')],
                         [9072000, 108864000, 27216000])

    def test_all_1280_single_parent_graph_rank_hand_shuffles(self):
        pairs = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        unique = set()
        checked = Counter()
        for motif in ('triangle', 'path4', 'cycle4'):
            for graph in motif_graphs(motif):
                vertices = tuple(sorted({s for edge in graph for s in edge}))
                for bits in product((0, 1), repeat=len(vertices)):
                    edges = motif_edges(pairs, graph, dict(zip(vertices, bits)))
                    certificate = graph_schedule(pairs, edges)
                    final_hands = certificate['hands']
                    self.assertNotIn(final_hands, unique)
                    unique.add(final_hands)
                    check_real_original_game(certificate)
                    profiles = [tuple(sorted(Counter(h).values(), reverse=True))
                                for h in final_hands]
                    self.assertEqual(profiles.count((2, 2, 1, 1)),
                                     {'triangle': 3, 'path4': 2, 'cycle4': 4}[motif])
                    checked[motif] += 1
        self.assertEqual(checked, {
            'triangle': 80, 'path4': 960, 'cycle4': 240})
        self.assertEqual(len(unique), 1280)

    def test_all_rank_pairings_construction(self):
        result = development_census()
        self.assertEqual(result['constructed_winners'],
                         {x: 3780 for x in ('triangle', 'path4', 'cycle4')})

    def test_five_edge_hall_failure_is_only_a_template_obstruction(self):
        # Physically legal five swaps, with two copies max per original rank,
        # but their fixed-rank-cut allowed-row sets are all identical 4-sets.
        pairs = ((1, 4), (2, 5), (3, 6), (7, 8), (9, 10))
        cut_boundaries = (3, 6, 7, 8, 9)
        when = {r: sum(c < r for c in cut_boundaries)
                for r in range(1, 11)}
        edges = ((0, 1, 4, 2), (0, 2, 4, 3),
                 (1, 0, 5, 1), (1, 2, 5, 3),
                 (2, 0, 6, 1))
        outgoing = [Counter() for _ in range(5)]
        allowed = []
        for u, v, x, y in edges:
            outgoing[u][x] += 1
            outgoing[v][y] += 1
            other_u = next(r for r in pairs[u] if r != x)
            other_v = next(r for r in pairs[v] if r != y)
            allowed.append(tuple(t for t in range(6)
                                 if t not in (when[other_u], when[other_v])))
        self.assertTrue(all(outgoing[s][r] <= 2 for s in range(5)
                            for r in pairs[s]))
        self.assertEqual(allowed, [(2, 3, 4, 5)] * 5)
        self.assertFalse(any(len(set(rows)) == 5 for rows in product(*allowed)))
        # This says NOTHING about whether the redistributed deal can win
        # with another chronological schedule; only the chosen template fails.

    def test_general_four_edge_graph_not_only_named_motifs(self):
        pairs = ((1, 10), (2, 9), (3, 8), (4, 7), (5, 6))
        # Four-edge graph with a triangular component and a pendant edge.
        edges = ((0, 1, 1, 2), (1, 2, 9, 3),
                 (2, 0, 8, 10), (2, 3, 3, 4))
        certificate = graph_schedule(pairs, edges)
        check_real_original_game(certificate)
        with self.assertRaises(AssertionError):
            graph_schedule(pairs, ((0, 1, 1, 2), (0, 2, 1, 3),
                                   (0, 3, 1, 4)))  # same rank 3x at seat0


if __name__ == '__main__':
    unittest.main()
