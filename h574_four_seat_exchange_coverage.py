"""H574: FIVE original-deal five-swap Hall coverage with FOUR full-rank seats.

This is a mathematical offline/full-information construction, not a legal
private-hand playing policy. Starting with pure two-rank-monopoly FIVE hands,
five pairwise card exchanges preserve a six-row collision-free winner if
at least FOUR original seats send both of their original rank types and
no original rank sends more than two physical copies. Two disjoint
simple-graph subclasses yield an exact 51.426 trillion NEW certified deals.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from random import Random
import json

from h571_five_star_swap_closure import matchings
from h573_odd_cycle_five_exchange import available_rows, find_rows


def motif_graphs(kind):
    """Enumerate 60 distinct labeled graphs of each five-edge motif.

    These are undirected simple graphs, edges sorted at both levels:
       cycle4_pendant: C4 plus one leaf attached to one cycle vertex
       triangle_tail: triangle plus a path of length two from a triangle vertex.
    Both have degree sequence 3,2,2,2,1.
    """
    assert kind in ('cycle4_pendant', 'triangle_tail')
    if kind == 'cycle4_pendant':
        for core in combinations(range(5), 4):
            leaf = next(s for s in range(5) if s not in core)
            root = core[0]
            for tail in permutations(core[1:]):
                if tail[0] > tail[-1]:
                    continue
                cycle = (root,) + tail
                cycle_edges = [tuple(sorted((cycle[i], cycle[(i+1)%4])))
                               for i in range(4)]
                for attachment in core:
                    edge = tuple(sorted((attachment, leaf)))
                    yield tuple(sorted(cycle_edges + [edge]))
    else:
        for triangle in combinations(range(5), 3):
            a, b, c = triangle
            triangle_edges = [(a, b), (b, c), (a, c)]
            other = tuple(s for s in range(5) if s not in triangle)
            for attachment in triangle:
                for middle, leaf in permutations(other):
                    yield tuple(sorted(
                        triangle_edges +
                        [tuple(sorted((attachment, middle))),
                         tuple(sorted((middle, leaf)))]))


def outgoing_rank_choices(pairs, graph):
    """The 96 distinct 2+1 source-rank assignments per five-edge graph.

    The degree-three seat sends two copies of one original rank and one
    copy of the other. The three degree-two seats send one of EACH rank.
    The single leaf chooses either original rank to send.
    """
    incidence = {seat: [] for seat in range(5)}
    for i, (u, v) in enumerate(graph):
        assert u < v
        incidence[u].append(i)
        incidence[v].append(i)
    assert sorted(len(v) for v in incidence.values()) == [1, 2, 2, 2, 3]
    center = next(s for s in incidence if len(incidence[s]) == 3)
    leaf = next(s for s in incidence if len(incidence[s]) == 1)
    degree_two = tuple(s for s in range(5) if len(incidence[s]) == 2)

    for duplicated_rank_bit in (0, 1):
        for duplicated_edges in combinations(incidence[center], 2):
            for bits in product((0, 1), repeat=4):
                chosen = {}
                for i in incidence[center]:
                    chosen[center, i] = pairs[center][
                        duplicated_rank_bit if i in duplicated_edges
                        else 1 - duplicated_rank_bit]
                for seat, bit in zip(degree_two, bits[:3]):
                    a, b = incidence[seat]
                    chosen[seat, a] = pairs[seat][bit]
                    chosen[seat, b] = pairs[seat][1 - bit]
                chosen[leaf, incidence[leaf][0]] = pairs[leaf][bits[3]]
                yield tuple((u, v, chosen[u, i], chosen[v, i])
                            for i, (u, v) in enumerate(graph))


def coverage_schedule(pairs, edges):
    """Exact physical winning rows, for any five swaps with 4+ covered seats."""
    pairs = tuple(tuple(pair) for pair in pairs)
    edges = tuple(tuple(edge) for edge in edges)
    assert len(pairs) == 5 and len(edges) == 5
    assert set(rank for pair in pairs for rank in pair) == set(range(1, 11))
    selected = [Counter() for _ in range(5)]
    for u, v, x, y in edges:
        assert u != v and 0 <= u < 5 and 0 <= v < 5
        assert x in pairs[u] and y in pairs[v]
        selected[u][x] += 1
        selected[v][y] += 1
    assert all(selected[s][rank] <= 2
               for s, pair in enumerate(pairs) for rank in pair)
    covered = sum(all(selected[s][rank] > 0 for rank in pair)
                  for s, pair in enumerate(pairs))
    assert covered >= 4

    allowed, times = available_rows(pairs, edges)
    assert all(len(timeslot) >= 4 for timeslot in allowed)
    # Four covered seats contribute 8 original-rank counting times.
    # Since all ten ranks together attain all SIX times, removing at most
    # two rank times leaves >=4 distinct forbidden times. Identical
    # four-slot allowed lists would provide only TWO forbidden times.
    excluded = set(range(6))
    all_forbidden = set().union(*(excluded - set(a) for a in allowed))
    assert len(all_forbidden) >= 4
    assert len(set().union(*map(set, allowed))) >= 5
    rows_for_edge = find_rows(allowed)

    original = [[None] * 5 for _ in range(6)]
    for s, (a, b) in enumerate(pairs):
        assert times[a] != times[b]
        original[times[a]][s] = a
        original[times[b]][s] = b
    for (u, v, x, y), row_number in zip(edges, rows_for_edge):
        assert original[row_number][u] in (None, x)
        assert original[row_number][v] in (None, y)
        original[row_number][u] = x
        original[row_number][v] = y

    for s, (a, b) in enumerate(pairs):
        stock = Counter({a: 3, b: 3})
        for row in original:
            if row[s] is not None:
                stock[row[s]] -= 1
                assert stock[row[s]] >= 0
        for row in original:
            if row[s] is None:
                chosen = next(rank for rank in (a, b) if stock[rank] > 0)
                stock[chosen] -= 1
                row[s] = chosen
        assert not +stock
    assert all(len(set(row)) == 5 for row in original)
    after = [row.copy() for row in original]
    for (u, v, x, y), row_number in zip(edges, rows_for_edge):
        assert after[row_number][u] == x and after[row_number][v] == y
        after[row_number][u], after[row_number][v] = y, x
    assert all(Counter(row) == Counter(other)
               for row, other in zip(original, after))
    assert all(len(set(row)) == 5 for row in after)

    hands = tuple(tuple(sorted(row[seat] for row in after))
                  for seat in range(5))
    assert Counter(rank for hand in hands for rank in hand) == Counter(
        {rank: 3 for rank in range(1, 11)})
    target = 1
    for row in after:
        while target <= 10 and row.count(target) == 1:
            target += 1
    assert target == 11
    return {'hands': hands, 'rows': tuple(tuple(row) for row in after),
            'edges': edges, 'target': target,
            'exchange_rows': tuple(rows_for_edge),
            'covered_rank_seats': covered}


def class_census():
    parents = 945 * factorial(5)
    graphs_per_type = 60
    choices_per_graph = 2 * 3 * (2**3) * 2  # 96: 2+1, three dual seats, leaf
    matrices_each = parents * graphs_per_type * choices_per_graph
    physical_choices_per_matrix = 6 * 3**8
    physical_each = matrices_each * physical_choices_per_matrix
    new = 2 * physical_each
    previous = 3632805401400
    total = previous + new
    denominator = factorial(30) // factorial(6)**5
    probability = Fraction(total, denominator)
    assert (matrices_each, physical_choices_per_matrix, physical_each) == (
        653184000, 39366, 25713241344000)
    assert total == 55059288089400
    assert probability == Fraction(9908809, 246710968504)
    return {'study': 'H574',
            'graphs_per_motif': graphs_per_type,
            'source_rank_assignments_per_graph': choices_per_graph,
            'rank_hand_matrices_per_motif': matrices_each,
            'physical_deals_per_motif': physical_each,
            'new_disjoint_physical_deals': new,
            'prior_h570_h573_physical_deals': previous,
            'cumulative_certified_five_physical_deals': total,
            'total_original_physical_deals': denominator,
            'exact_certified_fraction': str(probability),
            'one_in_approximately': 1 / float(probability),
            'offline_perfect_information_only': True,
            'untouched_championship_holdouts_used': False}


def development_audit():
    rng = Random(205741229)
    graph_types = ('cycle4_pendant', 'triangle_tail')
    graphs = {kind: list(motif_graphs(kind)) for kind in graph_types}
    for kind, collection in graphs.items():
        assert len(collection) == 60
        assert len(set(collection)) == 60
    assert set(graphs[graph_types[0]]).isdisjoint(set(graphs[graph_types[1]]))
    # The maximally constrained adjacent monopoly parent is not used as a
    # development random seed. It is an adversarial 11,520-profile census.
    pairs = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
    seen = set()
    counts = Counter()
    expected_profiles = Counter({
        (1, 1, 1, 1, 2): 1,
        (1, 1, 2, 2): 3,
        (1, 2, 3): 1})
    for kind in graph_types:
        for graph in graphs[kind]:
            possibilities = list(outgoing_rank_choices(pairs, graph))
            assert len(possibilities) == 96 and len(set(possibilities)) == 96
            for edges in possibilities:
                cert = coverage_schedule(pairs, edges)
                hands = cert['hands']
                assert hands not in seen
                seen.add(hands)
                profiles = Counter(tuple(sorted(Counter(hand).values()))
                                   for hand in hands)
                assert profiles == expected_profiles
                counts[kind] += 1
    assert len(seen) == 11520
    originals = list(matchings())
    for _ in range(12000):
        original = rng.choice(originals)
        kind = rng.choice(graph_types)
        graph = rng.choice(graphs[kind])
        edges = rng.choice(list(outgoing_rank_choices(original, graph)))
        coverage_schedule(original, edges)
        counts['fresh_originals'] += 1
    return {'exact_distinct_adjacent_parent_winners': dict(counts),
            'unique_full_parent_profiles': len(seen), **class_census()}


if __name__ == '__main__':
    print('H574_FULL ' + json.dumps(development_audit(), sort_keys=True))
