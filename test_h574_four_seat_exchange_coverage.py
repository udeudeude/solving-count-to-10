"""Independent original-engine audit of H574 FIVE four-seat full-rank coverage."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import factorial
from random import Random
import unittest

from game import play
from h571_five_star_swap_closure import matchings
from h574_four_seat_exchange_coverage import (
    motif_graphs, outgoing_rank_choices, coverage_schedule, class_census,
)


def check_canonical_engine(cert):
    hands, rows = cert['hands'], cert['rows']
    assert len(hands) == 5 and tuple(map(len, hands)) == (6,)*5
    assert len(rows) == 6 and all(len(set(row)) == 5 for row in rows)
    assert Counter(rank for hand in hands for rank in hand) == Counter(
        {rank: 3 for rank in range(1, 11)})

    def hindsight_policy(hand, target, history, seat, rng):
        action = rows[len(history)][seat]
        assert action in hand
        return action

    won, history = play(hands, hindsight_policy, Random(574),
                        trace=True, cards_per_turn=1)
    assert won and history[-1][2] == 11 and len(history) <= 6
    assert all(len(actions) == 5
               and len(set(rank for _, rank in actions)) == 5
               for _, actions, _ in history)


class H574FourCoveredSeats(unittest.TestCase):
    def test_exact_disjoint_probability_and_copy_count(self):
        result = class_census()
        self.assertEqual(result['rank_hand_matrices_per_motif'], 653184000)
        self.assertEqual(result['physical_deals_per_motif'], 25713241344000)
        self.assertEqual(result['new_disjoint_physical_deals'],
                         51426482688000)
        self.assertEqual(result['cumulative_certified_five_physical_deals'],
                         55059288089400)
        self.assertEqual(Fraction(result['exact_certified_fraction']),
                         Fraction(55059288089400,
                                  factorial(30) // factorial(6)**5))
        # Source center rank outgoing to TWO different seats: physically
        # 3 choices for which one stays; 2 orders for the two moved copies.
        # Remaining EIGHT split (2+1) rank types have 3 choices each.
        self.assertEqual((3*2) * 3**8, 39366)

    def test_complete_one_parent_original_game_and_unique_graph_classes(self):
        pair_parent = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        all_hands = {}
        profile = Counter({
            (1, 1, 1, 1, 2): 1, (1, 1, 2, 2): 3, (1, 2, 3): 1})
        by_motif = Counter()
        for motif in ('cycle4_pendant', 'triangle_tail'):
            graphs = list(motif_graphs(motif))
            self.assertEqual(len(graphs), 60)
            self.assertEqual(len(set(graphs)), 60)
            for graph in graphs:
                candidate_edges = list(outgoing_rank_choices(pair_parent, graph))
                self.assertEqual(len(candidate_edges), 96)
                self.assertEqual(len(set(candidate_edges)), 96)
                for edges in candidate_edges:
                    cert = coverage_schedule(pair_parent, edges)
                    self.assertEqual(cert['covered_rank_seats'], 4)
                    hands = cert['hands']
                    self.assertNotIn(hands, all_hands)
                    all_hands[hands] = motif
                    self.assertEqual(
                        Counter(tuple(sorted(Counter(hand).values()))
                                for hand in hands), profile)
                    check_canonical_engine(cert)
                    by_motif[motif] += 1
        self.assertEqual(dict(by_motif),
                         {'cycle4_pendant': 5760, 'triangle_tail': 5760})
        self.assertEqual(len(all_hands), 11520)

    def test_2500_independently_randomized_parent_and_graph_winners(self):
        rng = Random(205741251)
        parents = list(matchings())
        motifs = {
            k: list(motif_graphs(k))
            for k in ('cycle4_pendant', 'triangle_tail')
        }
        for index in range(2500):
            pair_parent = rng.choice(parents)
            motif = ('cycle4_pendant', 'triangle_tail')[index % 2]
            graph = rng.choice(motifs[motif])
            options = list(outgoing_rank_choices(pair_parent, graph))
            cert = coverage_schedule(pair_parent, rng.choice(options))
            check_canonical_engine(cert)

    def test_reject_insufficient_coverage_and_illegal_source_reuse(self):
        # The known H572 five-edge obstruction already contains a TRIANGLE
        # with locally different source ranks, but its other two seats
        # are wholly inactive. It must NOT be certified under H574.
        pairs = ((1, 4), (2, 5), (3, 6), (7, 8), (9, 10))
        bad = ((0, 1, 4, 2), (0, 2, 4, 3), (1, 0, 5, 1),
               (1, 2, 5, 3), (2, 0, 6, 1))
        with self.assertRaises(AssertionError):
            coverage_schedule(pairs, bad)

        g = next(iter(motif_graphs('cycle4_pendant')))
        canonical = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        good = list(next(outgoing_rank_choices(canonical, g)))
        center = max(range(5),
                     key=lambda s: sum(u == s or v == s
                                       for u,v,_,_ in good))
        # Every seat's own two-rank source requirement is inspected.
        self.assertEqual(
            sum(x in canonical[center] for u,v,x,y in good if u==center)
            + sum(y in canonical[center] for u,v,x,y in good if v==center),
            3)
        coverage_schedule(canonical, good)


if __name__ == '__main__':
    unittest.main()
