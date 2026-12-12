"""H577 skeptical checks independent of the constructive proof's internals."""
import unittest
from collections import Counter
from itertools import combinations, islice, product
from math import factorial
from random import Random

from game import deal, play
from h575_six_exchange_pair_flow import matchings, cuts_for
from h577_eight_swap_choosability import (
    GRAPHS, TYPE_A, TYPE_B, EDGES, REPRESENTATIVES, MONOMIALS,
    sources, allowed_rows, polynomial_coefficient, edge_color, construct,
    ending_hands, inverse_count, census
)


def independent_interpolation(graph, degrees):
    """Independent coefficient evaluation by a multivariate finite difference.

    Interpolation identity over a large prime:
      [x^d]P = sum_{0<=a_i<=d_i} P(a) /
                prod_i (-1)^(d_i-a_i) a_i! (d_i-a_i)!.
    Since integer coefficients have absolute magnitude <= 2^19,
    1_000_000_007 is sufficient to recover the exact signed integer.
    """
    prime = 1000000007
    adj = tuple((i, j) for i in range(8) for j in range(i + 1, 8)
                if set(graph[i]) & set(graph[j]))
    total = 0
    for point in product(*(range(d + 1) for d in degrees)):
        value = 1
        for i, j in adj:
            value = value * (point[i] - point[j]) % prime
            if not value:
                break
        if not value:
            continue
        denom = 1
        for a, d in zip(point, degrees):
            denom *= (-1 if (d-a) & 1 else 1) * factorial(a) * factorial(d-a)
            denom %= prime
        total = (total + value * pow(denom, -1, prime)) % prime
    return total if total <= prime//2 else total-prime


def independently_replay(hands, rows):
    assert Counter(r for h in hands for r in h) == Counter(
        {r: 3 for r in range(1, 11)})
    assert len(rows) == 6 and all(len(row) == 5 for row in rows)
    stock = tuple(Counter(h) for h in hands)

    def hindsight_policy(hand, target, history, player, rng):
        assert player < 5
        rank = rows[len(history)][player]
        assert rank in hand
        return rank

    won, history = play(hands, hindsight_policy, Random(577),
                        trace=True, cards_per_turn=1)
    assert won and history[-1][2] == 11
    assert len(history) <= 6
    assert tuple(Counter(h) for h in hands) == stock


def brute_inverse(hands):
    """Try all rank-origin choices, not the optimized reverse algorithm."""
    p = [Counter(hand) for hand in hands]
    candidates = []
    for rank in range(1, 11):
        owners = tuple(s for s in range(5) if p[s][rank] == 2)
        if not owners:
            owners = tuple(s for s in range(5) if p[s][rank] == 1)
        candidates.append(owners)
    found = 0
    for origins in product(*candidates):
        if Counter(origins) != Counter({s: 2 for s in range(5)}):
            continue
        arrows = Counter()
        for rank, origin in enumerate(origins, 1):
            for dest in range(5):
                if dest != origin:
                    assert p[dest][rank] <= 1
                    arrows[origin, dest] += p[dest][rank]
        edges = []
        for u, v in EDGES:
            if arrows[u, v] != arrows[v, u] or arrows[u, v] > 1:
                break
            if arrows[u, v] == 1:
                edges.append((u, v))
        else:
            if tuple(edges) in GRAPHS:
                found += 1
    return found


class H577SkepticalAudit(unittest.TestCase):
    def test_four_five_six_original_standard_rules(self):
        for count, sizes, limit in ((4, (8, 8, 7, 7), 7),
                                    (5, (6, 6, 6, 6, 6), 6),
                                    (6, (5, 5, 5, 5, 5, 5), 5)):
            hands = deal(count, Random(577000 + count))
            self.assertEqual(tuple(map(len, hands)), sizes)
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({r: 3 for r in range(1, 11)}))
            _, history = play(hands, lambda h, t, hist, s, rng: min(h),
                              Random(577), trace=True, cards_per_turn=1)
            self.assertLessEqual(len(history), limit)
            self.assertTrue(all(len(row) == count for _, row, _ in history))

    def test_two_independent_exact_polynomial_coefficients(self):
        for type_, graph in REPRESENTATIVES.items():
            powers, wanted = MONOMIALS[type_]
            self.assertLessEqual(max(powers), 3)
            self.assertEqual(polynomial_coefficient(graph, powers), wanted)
            self.assertEqual(independent_interpolation(graph, powers), wanted)

    def test_complete_graph_type_classification(self):
        self.assertEqual(len(GRAPHS), 45)
        shapes = Counter(tuple(sorted(Counter(
            s for edge in graph for s in edge).values()))
            for graph in GRAPHS)
        self.assertEqual(shapes, {TYPE_A: 15, TYPE_B: 30})
        self.assertEqual(sum(1 for _ in sources(GRAPHS[0],
                        ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10)))),
                         7776 if tuple(sorted(Counter(
                             s for edge in GRAPHS[0] for s in edge).values()))
                             == TYPE_A else 2592)

    def test_parent_matching_cut_coverage(self):
        parents = list(matchings())
        self.assertEqual(len(parents), 945)
        for parent in parents:
            cuts = cuts_for(parent)
            self.assertEqual(len(cuts), 5)
            self.assertTrue(all(any(a <= c < b for c in cuts)
                                for a, b in parent))

    def test_full_game_replay_fresh_parents(self):
        rng = Random(2077121304)
        parents = list(matchings())
        covered_graphs = set()
        for i in range(1100):
            parent = rng.choice(parents)
            graph_index = i % len(GRAPHS)
            graph = GRAPHS[graph_index]
            covered_graphs.add(graph_index)
            # Retrospective all-hands source generation, never a legal policy.
            swaps = next(islice(sources(graph, parent),
                                rng.randrange(60), None))
            hands, rows, times = construct(parent, swaps)
            self.assertEqual(ending_hands(parent, swaps), hands)
            independently_replay(hands, rows)
            allowed, _ = allowed_rows(parent, swaps, cuts_for(parent))
            self.assertTrue(all(color in a
                                for color, a in zip(times, allowed)))
            for j in range(8):
                for k in range(j):
                    if set(graph[j]) & set(graph[k]):
                        self.assertNotEqual(times[j], times[k])
        self.assertEqual(len(covered_graphs), 45)

    def test_independent_brute_force_origin_inversion(self):
        rng = Random(2077121508)
        parents = list(matchings())
        for i in range(160):
            parent = rng.choice(parents)
            graph = rng.choice(GRAPHS)
            swaps = next(islice(sources(graph, parent),
                                rng.randrange(80), None))
            hands = ending_hands(parent, swaps)
            self.assertGreater(inverse_count(hands), 0)
            self.assertEqual(inverse_count(hands), brute_inverse(hands))

    def test_bad_source_rejected(self):
        parent = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        swaps = list(next(sources(GRAPHS[0], parent)))
        u, v, x, y = swaps[0]
        swaps[0] = (u, v, 10, y)
        with self.assertRaises(AssertionError):
            construct(parent, swaps)

    def test_exact_complete_inverse_origin_census(self):
        report = census()
        self.assertEqual(report["new_distinct_physical_deals"],
                         40261221891072000)
        self.assertEqual(report["cumulative_certified"],
                         46847444480537400)
        self.assertEqual(report["physical_deals_per_matrix"], 6**6 * 3**4)
        self.assertEqual(report["by_type"][str(TYPE_A)]
                         ["distinct_rank_hand_matrices"], 6725376000)
        self.assertEqual(report["by_type"][str(TYPE_B)]
                         ["distinct_rank_hand_matrices"], 3928176000)


if __name__ == "__main__":
    unittest.main()
