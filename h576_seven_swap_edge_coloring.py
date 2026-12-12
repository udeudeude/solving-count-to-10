"""H576: SEVEN simple reciprocal owner exchanges preserve a FIVE-player victory.

Offline/full-information existence proof only. NOT a playable private-hand strategy.
Uses H575's independently proven balanced five-cut rank separation.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from random import Random

from h575_six_exchange_pair_flow import matchings, cuts_for

SEATS = tuple(range(5))
EDGES = tuple(combinations(SEATS, 2))
GRAPHS = tuple(g for g in combinations(EDGES, 7)
               if sorted(Counter(s for e in g for s in e).values())
               == [2, 3, 3, 3, 3])
assert len(GRAPHS) == 30


def sources(graph, pairs):
    """Enumerate all 2*6^4=2592 valid original-rank sources per graph."""
    incident = [[i for i, e in enumerate(graph) if s in e] for s in SEATS]
    options = []
    for s in SEATS:
        k = len(incident[s])
        assert k in (2, 3)
        patterns = [x for x in product((0, 1), repeat=k)
                    if sorted(Counter(x).values()) ==
                    ([1, 1] if k == 2 else [1, 2])]
        options.append([tuple(pairs[s][i] for i in x) for x in patterns])
    for selected in product(*options):
        chosen = {(s, i): r for s in SEATS
                  for i, r in zip(incident[s], selected[s])}
        yield tuple((u, v, chosen[u, i], chosen[v, i])
                    for i, (u, v) in enumerate(graph))


def permitted_rows(pairs, exchanges, cuts):
    times = {r: sum(r > c for c in cuts) for r in range(1, 11)}
    assert all(times[a] != times[b] for a, b in pairs)
    permitted = []
    for u, v, x, y in exchanges:
        other_u = next(r for r in pairs[u] if r != x)
        other_v = next(r for r in pairs[v] if r != y)
        permitted.append(tuple(t for t in range(6)
                               if t not in (times[other_u], times[other_v])))
    assert all(len(p) >= 4 for p in permitted)
    return permitted, times


def edge_color(graph, permitted):
    """Four-list greedy algorithm on the 3-degenerate line graph."""
    assert len(graph) == len(permitted) == 7
    remaining = set(range(7))
    elimination = []
    while remaining:
        e = next((i for i in sorted(remaining)
                  if sum(bool(set(graph[i]) & set(graph[j]))
                         for j in remaining if j != i) <= 3), None)
        assert e is not None, "Unexpected 4-core in seven-edge graph"
        elimination.append(e)
        remaining.remove(e)
    color = {}
    for e in reversed(elimination):
        occupied = {color[i] for i in color if set(graph[i]) & set(graph[e])}
        available = next((t for t in permitted[e] if t not in occupied), None)
        assert available is not None
        color[e] = available
    return tuple(color[i] for i in range(7))


def construct(pairs, exchanges, cuts=None):
    """Return (final dealt hands, six actual winning rows, exchange times)."""
    assert len(pairs) == 5
    assert sorted(x for pair in pairs for x in pair) == list(range(1, 11))
    graph = tuple((u, v) for u, v, _, _ in exchanges)
    assert graph in GRAPHS
    outgoing = [Counter() for _ in SEATS]
    for u, v, x, y in exchanges:
        assert x in pairs[u] and y in pairs[v]
        outgoing[u][x] += 1
        outgoing[v][y] += 1
    assert all(1 <= outgoing[s][r] <= 2
               for s in SEATS for r in pairs[s])
    permitted, times = permitted_rows(
        pairs, exchanges, cuts if cuts is not None else cuts_for(pairs))
    appointments = edge_color(graph, permitted)
    rows = [[None] * 5 for _ in range(6)]
    for s, (a, b) in enumerate(pairs):
        rows[times[a]][s] = a
        rows[times[b]][s] = b
    for (u, v, x, y), t in zip(exchanges, appointments):
        assert rows[t][u] in (None, x) and rows[t][v] in (None, y)
        rows[t][u], rows[t][v] = x, y
    for s, (a, b) in enumerate(pairs):
        stock = Counter({a: 3, b: 3})
        for row in rows:
            if row[s] is not None:
                stock[row[s]] -= 1
        assert min(stock.values()) >= 0
        for row in rows:
            if row[s] is None:
                v = next(x for x in (a, b) if stock[x])
                row[s] = v
                stock[v] -= 1
        assert not +stock
    before = tuple(tuple(row) for row in rows)
    for (u, v, x, y), t in zip(exchanges, appointments):
        assert rows[t][u] == x and rows[t][v] == y
        rows[t][u], rows[t][v] = y, x
    assert all(Counter(a) == Counter(b) for a, b in zip(before, rows))
    hands = tuple(tuple(row[s] for row in rows) for s in SEATS)
    count = 1
    for row in rows:
        assert len(set(row)) == 5
        frequencies = Counter(row)
        while count <= 10 and frequencies[count] == 1:
            count += 1
    assert count == 11
    assert Counter(r for h in hands for r in h) == Counter(
        {r: 3 for r in range(1, 11)})
    return hands, tuple(tuple(row) for row in rows), appointments


def inverse_count(hands):
    """EXHAUSTIVE count of valid numerical monopoly origins for an ending matrix.

    Four triple-split ranks must be bijectively assigned to four degree-3
    original seats. The other six rank origins are uniquely fixed by majority
    ownership. Validate that reciprocal one-card swaps make a simple graph.
    """
    p = [Counter(h) for h in hands]
    triple = [r for r in range(1, 11)
              if sorted(c[r] for c in p if c[r]) == [1, 1, 1]]
    centers = [s for s in SEATS
               if sorted(p[s].values()) == [1, 1, 1, 1, 2]]
    leaves = [s for s in SEATS
              if sorted(p[s].values()) == [1, 1, 2, 2]]
    if len(triple) != 4 or len(centers) != 4 or len(leaves) != 1:
        return 0
    known = Counter()
    for r in range(1, 11):
        if r in triple:
            continue
        src = [s for s in SEATS if p[s][r] == 2]
        dst = [s for s in SEATS if p[s][r] == 1]
        if len(src) != 1 or len(dst) != 1:
            return 0
        known[src[0], dst[0]] += 1
    result = 0
    for rank_perm in permutations(triple):
        if any(not p[s][r] for s, r in zip(centers, rank_perm)):
            continue
        arrows = known.copy()
        for src, r in zip(centers, rank_perm):
            for dst in SEATS:
                if dst != src and p[dst][r]:
                    arrows[src, dst] += 1
        edges, good = [], True
        for u, v in EDGES:
            if arrows[u, v] != arrows[v, u] or arrows[u, v] > 1:
                good = False
                break
            if arrows[u, v]:
                edges.append((u, v))
        if good and tuple(edges) in GRAPHS:
            result += 1
    assert result >= 1
    return result


def census():
    """Exact orbit-stabilizer-like census over 77,760 canonical-parent cases.

    Numerical rank relabeling maps the canonical parent to each of the
    945*120 distinct labeled monopoly parents. An endpoint represented
    by m possible monopoly parents contributes 1/m to the distinct count.
    """
    parent = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
    observed, unique = Counter(), set()
    for graph in GRAPHS:
        for exchange in sources(graph, parent):
            hands, _, _ = construct(parent, exchange)
            key = tuple(tuple(sorted(h)) for h in hands)
            assert key not in unique
            unique.add(key)
            observed[inverse_count(hands)] += 1
    assert len(unique) == 30 * 6**4 * 2 == 77760
    assert observed == Counter({1: 39360, 2: 30720, 4: 1920, 6: 5760})
    numerical = 945 * factorial(5) * sum(
        (Fraction(count, origins) for origins, count in observed.items()),
        Fraction())
    assert numerical.denominator == 1
    physical_per_matrix = 6**4 * 3**6
    new = int(numerical) * physical_per_matrix
    prior = 569324114969400
    sample_space = factorial(30) // factorial(6)**5
    assert int(numerical) == 6368544000
    assert new == 6016898474496000
    return {
        "seven_edge_graphs": len(GRAPHS),
        "outgoing_rank_choices_per_graph": 2592,
        "fixed_parent_descriptions": len(unique),
        "possible_parent_histogram": dict(sorted(observed.items())),
        "new_rank_hand_matrices": int(numerical),
        "physical_deals_per_matrix": physical_per_matrix,
        "new_distinct_winnable_physical_deals": new,
        "previously_proved_physical_deals": prior,
        "cumulative_proved_physical_deals": prior + new,
        "exact_lower_bound_fraction": str(Fraction(prior + new, sample_space)),
        "inverse_fraction": float(Fraction(sample_space, prior + new)),
    }


if __name__ == "__main__":
    import argparse
    import json
    p = argparse.ArgumentParser()
    p.add_argument("--census", action="store_true")
    p.add_argument("--trials", type=int, default=2000)
    p.add_argument("--offset", type=int, default=0)
    args = p.parse_args()
    if args.census:
        print(json.dumps(census(), sort_keys=True, indent=2))
    else:
        parents = list(matchings())
        rng = Random(57612000 + args.offset)
        for i in range(args.trials):
            parent = rng.choice(parents)
            graph = rng.choice(GRAPHS)
            exchanges = tuple(sources(graph, parent))
            choice = rng.choice(exchanges)
            hands, rows, colors = construct(parent, choice)
            assert inverse_count(hands) >= 1
        print("H576 PASS", args.trials, "fresh original-parent certificates")
