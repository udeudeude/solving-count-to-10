"""H577: universal eight-exchange FIVE perfect-information win certificates.

A two-representative Alon-Tarsi / Combinatorial Nullstellensatz proof certifies
the appointment lists, unlike H576's three-degenerate seven-edge proof.
THIS IS AN OMNISCIENT OFFLINE ORACLE, NEVER A LEGAL PRIVATE-HAND POLICY.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import factorial
from random import Random

from h575_six_exchange_pair_flow import matchings, cuts_for

SEATS = tuple(range(5))
EDGES = tuple(combinations(SEATS, 2))
TYPE_A = (3, 3, 3, 3, 4)
TYPE_B = (2, 3, 3, 4, 4)
GRAPHS = tuple(g for g in combinations(EDGES, 8)
               if tuple(sorted(Counter(s for edge in g for s in edge).values()))
               in (TYPE_A, TYPE_B))
assert len(GRAPHS) == 45

REPRESENTATIVES = {
    TYPE_A: ((0, 1), (0, 2), (0, 3), (0, 4),
             (1, 2), (1, 3), (2, 4), (3, 4)),
    TYPE_B: ((0, 1), (0, 2), (0, 3), (0, 4),
             (1, 2), (1, 3), (1, 4), (2, 3)),
}
# x_i refers to the i-th edge of each representative, in the order above.
# Nonzero exact coefficients imply 4-edge-choosability for EACH graph type.
MONOMIALS = {
    TYPE_A: ((1, 1, 3, 3, 2, 3, 3, 2), -2),
    TYPE_B: ((2, 2, 3, 2, 3, 2, 3, 2), -3),
}


def adjacent_pairs(graph):
    return tuple((i, j) for i in range(len(graph))
                 for j in range(i + 1, len(graph))
                 if set(graph[i]) & set(graph[j]))


def polynomial_coefficient(graph, degrees):
    """Exact integer coefficient of monomial in product(x_i-x_j)."""
    assert len(graph) == len(degrees) == 8
    adjacent = adjacent_pairs(graph)
    assert sum(degrees) == len(adjacent)
    places = tuple(4**i for i in range(8))
    coefficients = {0: 1}
    for i, j in adjacent:
        updated = defaultdict(int)
        pi, pj = places[i], places[j]
        for code, coefficient in coefficients.items():
            if code // pi % 4 < degrees[i]:
                updated[code + pi] += coefficient
            if code // pj % 4 < degrees[j]:
                updated[code + pj] -= coefficient
        coefficients = {code: v for code, v in updated.items() if v}
    return coefficients.get(sum(x * p for x, p in zip(degrees, places)), 0)


def verify_polynomials():
    return {type_: polynomial_coefficient(REPRESENTATIVES[type_],
                                         MONOMIALS[type_][0])
            for type_ in (TYPE_A, TYPE_B)}


def sources(graph, pairs):
    """All physically legal outgoing rank selections for eight simple swaps."""
    incidents = [[i for i, edge in enumerate(graph) if seat in edge]
                 for seat in SEATS]
    patterns = []
    for seat in SEATS:
        degree = len(incidents[seat])
        masks = [mask for mask in product((0, 1), repeat=degree)
                 if sorted(Counter(mask).values()) ==
                 {2: [1, 1], 3: [1, 2], 4: [2, 2]}[degree]]
        patterns.append([tuple(pairs[seat][v] for v in mask)
                         for mask in masks])
    for selections in product(*patterns):
        lookup = {(seat, edge): rank for seat in SEATS
                  for edge, rank in zip(incidents[seat], selections[seat])}
        yield tuple((u, v, lookup[u, i], lookup[v, i])
                    for i, (u, v) in enumerate(graph))


def allowed_rows(pairs, swaps, cuts):
    times = {r: sum(r > c for c in cuts) for r in range(1, 11)}
    assert all(times[a] != times[b] for a, b in pairs)
    lists = []
    for u, v, x, y in swaps:
        assert x in pairs[u] and y in pairs[v]
        other_u = next(r for r in pairs[u] if r != x)
        other_v = next(r for r in pairs[v] if r != y)
        lists.append(tuple(t for t in range(6)
                           if t not in (times[other_u], times[other_v])))
    assert all(len(lst) >= 4 for lst in lists)
    return lists, times


def edge_color(graph, lists):
    """Exact finite appointment search; the nonzero coefficients prove success."""
    assert len(graph) == len(lists) == 8
    adjacent = [tuple(j for j in range(8) if j != i and
                      (set(graph[j]) & set(graph[i])))
                for i in range(8)]
    colors = [-1] * 8

    def search(remaining):
        if not remaining:
            return True
        options = []
        for i in remaining:
            used = {colors[j] for j in adjacent[i] if colors[j] >= 0}
            possible = [t for t in lists[i] if t not in used]
            if not possible:
                return False
            options.append((len(possible), -len(adjacent[i]), i, possible))
        _, _, i, available = min(options)
        rest = tuple(j for j in remaining if j != i)
        for t in available:
            colors[i] = t
            if search(rest):
                return True
        colors[i] = -1
        return False

    assert search(tuple(range(8))), "Contradiction to 4-edge-choosability"
    return tuple(colors)


def ending_hands(pairs, swaps):
    """Physical owner-swap result, independent of any schedule construction."""
    graph = tuple((u, v) for u, v, _, _ in swaps)
    assert graph in GRAPHS
    stock = [Counter({a: 3, b: 3}) for a, b in pairs]
    for u, v, x, y in swaps:
        assert x in pairs[u] and y in pairs[v]
        stock[u][x] -= 1
        stock[u][y] += 1
        stock[v][y] -= 1
        stock[v][x] += 1
    assert all(sum(h.values()) == 6 and min(h.values()) >= 0
               for h in stock)
    return tuple(tuple(sorted(h.elements())) for h in stock)


def construct(pairs, swaps, cuts=None):
    """Return (physical hands, six legal winning rows, swap-appointment rows)."""
    assert len(pairs) == 5
    assert sorted(r for pr in pairs for r in pr) == list(range(1, 11))
    graph = tuple((u, v) for u, v, _, _ in swaps)
    assert graph in GRAPHS
    outgoing = [Counter() for _ in SEATS]
    for u, v, x, y in swaps:
        assert x in pairs[u] and y in pairs[v]
        outgoing[u][x] += 1
        outgoing[v][y] += 1
    assert all(1 <= outgoing[s][r] <= 2
               for s in SEATS for r in pairs[s])
    lists, times = allowed_rows(
        pairs, swaps, cuts if cuts is not None else cuts_for(pairs))
    appointments = edge_color(graph, lists)
    rows = [[None] * 5 for _ in range(6)]
    for seat, (a, b) in enumerate(pairs):
        rows[times[a]][seat] = a
        rows[times[b]][seat] = b
    for (u, v, x, y), row in zip(swaps, appointments):
        assert rows[row][u] in (None, x)
        assert rows[row][v] in (None, y)
        rows[row][u], rows[row][v] = x, y
    for seat, (a, b) in enumerate(pairs):
        remaining = Counter({a: 3, b: 3})
        for row in rows:
            if row[seat] is not None:
                remaining[row[seat]] -= 1
        assert min(remaining.values()) >= 0
        for row in rows:
            if row[seat] is None:
                rank = next(r for r in (a, b) if remaining[r] > 0)
                row[seat] = rank
                remaining[rank] -= 1
        assert not +remaining
    before = tuple(tuple(row) for row in rows)
    for (u, v, x, y), row in zip(swaps, appointments):
        assert rows[row][u] == x and rows[row][v] == y
        rows[row][u], rows[row][v] = y, x
    assert all(Counter(a) == Counter(b) for a, b in zip(before, rows))
    hands = tuple(tuple(sorted(row[seat] for row in rows))
                  for seat in SEATS)
    assert hands == ending_hands(pairs, swaps)
    assert all(len(set(row)) == 5 for row in rows)
    assert Counter(r for row in rows for r in row) == Counter(
        {r: 3 for r in range(1, 11)})
    target = 1
    for row in rows:
        counts = Counter(row)
        while target <= 10 and counts[target] == 1:
            target += 1
    assert target == 11
    return hands, tuple(tuple(row) for row in rows), appointments


def inverse_count(hands):
    """Count ALL possible original pure-monopoly parents, not just one known.

    A rank split (2,1) has forced parent at the double-copy seat; each (1,1,1)
    rank has three possible parents. Enumerate all rank-source choices subject
    to two original ranks per player, reciprocal SIMPLE edges, exactly 8 edges.
    """
    p = [Counter(hand) for hand in hands]
    triple = [r for r in range(1, 11)
              if sorted(c[r] for c in p if c[r]) == [1, 1, 1]]
    majority = [r for r in range(1, 11)
                if sorted(c[r] for c in p if c[r]) == [1, 2]]
    if len(triple) != 6 or len(majority) != 4:
        return 0
    profiles = tuple(sorted(tuple(sorted(c.values())) for c in p))
    type_a = tuple(sorted([(1, 1, 1, 1, 1, 1)] +
                          [(1, 1, 1, 1, 2)] * 4))
    type_b = tuple(sorted([(1, 1, 1, 1, 1, 1)] * 2 +
                          [(1, 1, 1, 1, 2)] * 2 + [(1, 1, 2, 2)]))
    if profiles not in (type_a, type_b):
        return 0
    expected = TYPE_A if profiles == type_a else TYPE_B
    capacity = [2] * 5
    arcs = Counter()
    for r in majority:
        origin = next(s for s in SEATS if p[s][r] == 2)
        dest = next(s for s in SEATS if s != origin and p[s][r] == 1)
        capacity[origin] -= 1
        arcs[origin, dest] += 1
    if min(capacity) < 0:
        return 0
    candidates = [tuple(s for s in SEATS if p[s][r] == 1)
                  for r in triple]
    result = 0

    def visit(index):
        nonlocal result
        if index == 6:
            if any(capacity):
                return
            graph = []
            for u, v in EDGES:
                if arcs[u, v] != arcs[v, u] or arcs[u, v] > 1:
                    return
                if arcs[u, v]:
                    graph.append((u, v))
            if len(graph) != 8:
                return
            degree = tuple(sorted(Counter(s for e in graph for s in e)
                                  .values()))
            if degree == expected:
                result += 1
            return
        for origin in candidates[index]:
            if capacity[origin] == 0:
                continue
            capacity[origin] -= 1
            moved = tuple(s for s in candidates[index] if s != origin)
            for dest in moved:
                arcs[origin, dest] += 1
            if all(arcs[origin, dest] <= 1 for dest in moved):
                visit(index + 1)
            for dest in moved:
                arcs[origin, dest] -= 1
            capacity[origin] += 1

    visit(0)
    return result


def census():
    """Exact inverse-parent weighted enumeration, 194,400 canonical descriptions."""
    parent = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
    observed = {TYPE_A: Counter(), TYPE_B: Counter()}
    for graph in GRAPHS:
        type_ = tuple(sorted(Counter(s for e in graph for s in e).values()))
        for swaps in sources(graph, parent):
            hands = ending_hands(parent, swaps)
            m = inverse_count(hands)
            assert m > 0
            observed[type_][m] += 1
    assert sum(observed[TYPE_A].values()) == 15 * 7776
    assert sum(observed[TYPE_B].values()) == 30 * 2592
    by_type = {}
    parents = 945 * factorial(5)
    physical_factor = 6**6 * 3**4
    for type_, histogram in observed.items():
        numerical = parents * sum(
            (Fraction(amount, origins)
             for origins, amount in histogram.items()), Fraction())
        assert numerical.denominator == 1
        by_type[str(type_)] = {
            "inverse_origin_histogram": dict(sorted(histogram.items())),
            "distinct_rank_hand_matrices": int(numerical),
            "new_physical_deals": int(numerical) * physical_factor,
        }
    new = sum(v["new_physical_deals"] for v in by_type.values())
    prior = 6586222589465400
    universe = factorial(30) // factorial(6)**5
    return {
        "by_type": by_type,
        "physical_deals_per_matrix": physical_factor,
        "new_distinct_physical_deals": new,
        "previous_certified": prior,
        "cumulative_certified": prior + new,
        "exact_lower_bound_fraction": str(Fraction(prior + new, universe)),
        "inverse_fraction": float(Fraction(universe, prior + new)),
    }


def sampled_certificates(n=2000, offset=0):
    from itertools import islice
    rng = Random(2077121200 + offset)
    all_parents = list(matchings())
    for i in range(n):
        parent = rng.choice(all_parents)
        graph = rng.choice(GRAPHS)
        # Vary graph, orientation, all 945 possible original pair matchings.
        degree = tuple(sorted(Counter(s for e in graph for s in e).values()))
        options = 7776 if degree == TYPE_A else 2592
        index = rng.randrange(options)
        swaps = next(islice(sources(graph, parent), index, None))
        hands, rows, appointments = construct(parent, swaps)
        assert inverse_count(hands) > 0
    return {"verified_original_full_game_certificates": n,
            "seed_offset": offset, "all_won": True}


if __name__ == "__main__":
    import argparse
    import json
    p = argparse.ArgumentParser()
    p.add_argument("--census", action="store_true")
    p.add_argument("--trials", type=int, default=2000)
    p.add_argument("--offset", type=int, default=0)
    args = p.parse_args()
    assert verify_polynomials() == {TYPE_A: -2, TYPE_B: -3}
    result = census() if args.census else sampled_certificates(
        args.trials, args.offset)
    print("H577_COMPLETE", json.dumps(result, indent=2, sort_keys=True))
