"""H572: four-edge graph exchange theorem and three disjoint FIVE winning classes.

Offline FULL INFORMATION mathematical construction, not private play.
Start with a five-seat pure-monopoly numerical rank pair deal.
At most 4 separate pairwise card swaps along edges of ANY graph on the seats,
with at most two selected cards of either original rank per seat, preserve
six-round win by synchronized original row actions. Six rows and at most two
forbidden times per edge give Hall's distinct-row scheduling theorem.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial
from random import Random
import json

from h571_five_star_swap_closure import matchings, cuts_for


def graph_schedule(pairs, edges):
    """Every edge is (seat_u, seat_v, u_rank, v_rank).

    Each edge swaps one physical source card between the endpoint seats.
    No more than 4 edges, and per-player at most 2 cards of either original
    rank; each swap receives its own row. Returns independently verified
    hands and complete six-row full-information winning schedule.
    """
    pairs = tuple(tuple(x) for x in pairs)
    edges = tuple(tuple(e) for e in edges)
    assert len(pairs) == 5
    assert set(rank for pair in pairs for rank in pair) == set(range(1, 11))
    assert 1 <= len(edges) <= 4
    selected = [Counter() for _ in range(5)]
    for u, v, x, y in edges:
        assert 0 <= u < 5 and 0 <= v < 5 and u != v
        assert x in pairs[u] and y in pairs[v]
        selected[u][x] += 1
        selected[v][y] += 1
    assert all(c[x] <= 2 for seat, c in enumerate(selected)
               for x in pairs[seat])

    cuts = cuts_for(pairs)
    when = {rank: sum(b < rank for b in cuts) for rank in range(1, 11)}
    allowed = []
    for u, v, x, y in edges:
        ux = next(z for z in pairs[u] if z != x)
        vy = next(z for z in pairs[v] if z != y)
        times = tuple(t for t in range(6)
                      if t != when[ux] and t != when[vy])
        assert len(times) >= 4
        allowed.append(times)
    # Four allowed-row lists of size >=4 necessarily have an injective
    # representative; find it explicitly to test the constructive proof.
    row_for_edge = [-1] * len(edges)

    def assign(i, used):
        if i == len(edges):
            return True
        for row in allowed[i]:
            if row not in used:
                row_for_edge[i] = row
                if assign(i + 1, used | {row}):
                    return True
        row_for_edge[i] = -1
        return False

    assert assign(0, set())
    assert len(set(row_for_edge)) == len(edges)

    original_hands = [Counter({a: 3, b: 3}) for a, b in pairs]
    original_rows = [[None] * 5 for _ in range(6)]
    for seat, (a, b) in enumerate(pairs):
        assert when[a] != when[b]
        original_rows[when[a]][seat] = a
        original_rows[when[b]][seat] = b
    for (u, v, x, y), row in zip(edges, row_for_edge):
        assert original_rows[row][u] in (None, x)
        assert original_rows[row][v] in (None, y)
        original_rows[row][u] = x
        original_rows[row][v] = y
    for seat, pair in enumerate(pairs):
        stock = original_hands[seat].copy()
        for row in original_rows:
            if row[seat] is not None:
                stock[row[seat]] -= 1
                assert stock[row[seat]] >= 0
        for row in original_rows:
            if row[seat] is None:
                rank = next(rank for rank in pair if stock[rank] > 0)
                row[seat] = rank
                stock[rank] -= 1
        assert not +stock
    assert all(len(set(row)) == 5 for row in original_rows)

    new_hands = [h.copy() for h in original_hands]
    new_rows = [row.copy() for row in original_rows]
    for (u, v, x, y), row in zip(edges, row_for_edge):
        assert new_rows[row][u] == x and new_rows[row][v] == y
        new_hands[u][x] -= 1
        new_hands[v][x] += 1
        new_hands[v][y] -= 1
        new_hands[u][y] += 1
        new_rows[row][u] = y
        new_rows[row][v] = x
    assert all(Counter(a) == Counter(b)
               for a, b in zip(original_rows, new_rows))
    assert all(len(set(row)) == 5 for row in new_rows)
    stock = [h.copy() for h in new_hands]
    target = 1
    for row in new_rows:
        for seat, rank in enumerate(row):
            assert stock[seat][rank] > 0
            stock[seat][rank] -= 1
        while target <= 10 and row.count(target) == 1:
            target += 1
    assert target == 11
    assert all(not +h for h in stock)
    return {
        'hands': tuple(tuple(sorted(h.elements())) for h in new_hands),
        'rows': tuple(tuple(row) for row in new_rows),
        'exchange_rows': tuple(row_for_edge),
        'end_target': target,
        'edges': edges,
    }


def motif_edges(pairs, undirected_edges, choices):
    """Build original-rank choices on triangle, 4-path or 4-cycle.

    Vertex degree1: choose either original rank. Vertex degree2: choose
    opposite original ranks, orientation set by its choice bit.
    """
    endpoints = tuple(tuple(e) for e in undirected_edges)
    incidence = {seat: [] for seat in range(5)}
    for i, (u, v) in enumerate(endpoints):
        assert u != v and 0 <= u < 5 and 0 <= v < 5
        incidence[u].append(i)
        incidence[v].append(i)
    selected = {}
    for seat, connected in incidence.items():
        if not connected:
            continue
        assert len(connected) <= 2
        a, b = pairs[seat]
        if len(connected) == 1:
            selected[seat, connected[0]] = (a, b)[choices[seat]]
        else:
            rank_order = ((a, b), (b, a))[choices[seat]]
            for index, rank in zip(sorted(connected), rank_order):
                selected[seat, index] = rank
    return tuple((u, v, selected[u, i], selected[v, i])
                 for i, (u, v) in enumerate(endpoints))


def motif_graphs(kind):
    """Yield all distinct labeled edge shapes on five seats.

    triangle: 10 choices of 3 seats (one triangle per choice).
    path4: 5 choices of 4 seats and 4!/2 = 12 undirected paths.
    cycle4: 5 choices of 4 seats and (4-1)!/2 = 3 undirected cycles.
    """
    assert kind in ('triangle', 'path4', 'cycle4')
    if kind == 'triangle':
        for vs in combinations(range(5), 3):
            yield ((vs[0], vs[1]), (vs[1], vs[2]), (vs[2], vs[0]))
    elif kind == 'path4':
        for vs in combinations(range(5), 4):
            for ordering in permutations(vs):
                if ordering[0] < ordering[-1]:
                    yield tuple((ordering[i], ordering[i + 1])
                                for i in range(3))
    else:
        for vs in combinations(range(5), 4):
            root = vs[0]
            for rest in permutations(vs[1:]):
                if rest[0] < rest[-1]:
                    ordering = (root,) + rest
                    yield tuple((ordering[i], ordering[(i + 1) % 4])
                                for i in range(4))


def class_census():
    original_parents = 945 * factorial(5)
    types = {
        'triangle': (10, 2**3, 3**6),
        'path4': (5 * 12, 2**4, 3**6),
        'cycle4': (5 * 3, 2**4, 3**8),
    }
    result = {}
    new = 0
    for name, (graphs, configurations, physical_multiplier) in types.items():
        matrices = original_parents * graphs * configurations
        physical = matrices * physical_multiplier
        result[name] = {
            'graphs_per_labeled_parent': graphs,
            'choices_per_graph': configurations,
            'rank_hand_matrices': matrices,
            'physical_multiplier': physical_multiplier,
            'physical_deals': physical,
        }
        new += physical
    assert [result[k]['physical_deals'] for k in types] == [
        6613488000, 79361856000, 178564176000]
    assert new == 264539520000
    # These motifs have respectively 3, 2 or 4 seats with (2,2,1,1),
    # whereas H570 has none and H571 has <=1 such seat.
    prior_h570_h571 = 261249219000
    grand = prior_h570_h571 + new
    denominator = factorial(30) // factorial(6)**5
    probability = Fraction(grand, denominator)
    assert grand == 525788739000
    assert probability == Fraction(4636585, 12088837456696)
    return {
        'study': 'H572', 'new_exchange_graph_winnable_deals': new,
        'previous_disjoint_h570_h571': prior_h570_h571,
        'new_total_proved_physical_deals': grand,
        'physical_deal_denominator': denominator,
        'exact_original_deal_probability': str(probability),
        'one_in_approximately': float(1 / probability),
        'classes': result,
        'offline_full_information_only': True,
        'no_championship_holdouts_consumed': True,
    }


def development_census():
    rng = Random(20572122016)
    certificates = Counter()
    for pairs in matchings():
        for kind in ('triangle', 'path4', 'cycle4'):
            graphs = list(motif_graphs(kind))
            for _ in range(4):
                graph = rng.choice(graphs)
                involved = sorted({s for edge in graph for s in edge})
                choices = {s: rng.randrange(2) for s in involved}
                edges = motif_edges(pairs, graph, choices)
                graph_schedule(pairs, edges)
                certificates[kind] += 1
    assert dict(certificates) == {k: 945 * 4 for k in
                                  ('triangle', 'path4', 'cycle4')}
    return {'constructed_winners': dict(certificates), **class_census()}


if __name__ == '__main__':
    print('H572_COMPLETE ' + json.dumps(development_census(),
                                        sort_keys=True))
