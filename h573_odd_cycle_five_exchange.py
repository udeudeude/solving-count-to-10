"""H573: five-exchange odd-cycle theorem for original FIVE STANDARD.

Offline perfect-information existence certificates, not playable private policies.
Any five physical pair-swaps from a pure two-rank-monopoly five-seat parent
remain winnable when all five seats participate twice and each sends one
copy of each of its two original rank types. The only possible loopless
exchange multigraphs are a five-cycle or a triangle plus a double edge.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from random import Random
import json

from h571_five_star_swap_closure import matchings, cuts_for


def five_cycles():
    """All 12 unoriented labeled five-cycles, rooted at seat zero."""
    for tail in permutations(range(1, 5)):
        if tail[0] < tail[-1]:
            yield (0,) + tail


def five_cycle_edges(pairs, cycle, choice):
    """Each vertex sends opposite original ranks to its two neighbors."""
    assert len(cycle) == 5 and set(cycle) == set(range(5))
    assert len(choice) == 5
    return tuple((u, v, pairs[u][choice[u]], pairs[v][1 - choice[v]])
                 for u, v in zip(cycle, cycle[1:] + cycle[:1]))


def triangle_parallel_edges(pairs, triangle, choice):
    """Three-cycle plus a pair of parallel edges on the two other seats."""
    assert len(triangle) == 3 and len(set(triangle)) == 3
    assert len(choice) == 3
    other = tuple(s for s in range(5) if s not in triangle)
    selected = dict(zip(triangle, choice))
    edges = []
    for u, v in zip(triangle, triangle[1:] + triangle[:1]):
        edges.append((u, v, pairs[u][selected[u]],
                      pairs[v][1 - selected[v]]))
    u, v = other
    edges.extend(((u, v, pairs[u][0], pairs[v][0]),
                  (u, v, pairs[u][1], pairs[v][1])))
    return tuple(edges)


def odd_cycle_witness(pairs, edges, edge_indices):
    """Check a genuinely odd cycle with alternating original rank types.

    Returns True only if selected edges form a SIMPLE 3- or 5-cycle
    and each cycle vertex contributes one of each original rank.
    """
    selected = [edges[i] for i in edge_indices]
    n = len(selected)
    if n not in (3, 5) or len(set(edge_indices)) != n:
        return False
    graph = {}
    names = set()
    for u, v, x, y in selected:
        if u == v or tuple(sorted((u, v))) in names:
            return False
        names.add(tuple(sorted((u, v))))
        graph.setdefault(u, []).append((v, x))
        graph.setdefault(v, []).append((u, y))
    if len(graph) != n or any(len(adj) != 2 for adj in graph.values()):
        return False
    # A 2-regular SIMPLE graph with three or five vertices is connected
    # if it has n edges: otherwise a component would have >=3 vertices,
    # and n=5 cannot split into two components each size >=3.
    for seat, adjacent in graph.items():
        if set(rank for _, rank in adjacent) != set(pairs[seat]):
            return False
    return True


def available_rows(pairs, edges):
    cuts = cuts_for(pairs)
    time = {rank: sum(c < rank for c in cuts) for rank in range(1, 11)}
    allowed = []
    for u, v, x, y in edges:
        other_x = next(rank for rank in pairs[u] if rank != x)
        other_y = next(rank for rank in pairs[v] if rank != y)
        allowed.append(tuple(t for t in range(6)
                             if t != time[other_x] and t != time[other_y]))
    return allowed, time


def find_rows(allowed):
    """Hall matching, independent of caller edge ordering."""
    indexed = sorted(range(len(allowed)), key=lambda i: (len(allowed[i]), i))
    output = [-1] * len(allowed)

    def try_match(k, used):
        if k == len(indexed):
            return True
        edge = indexed[k]
        for row in allowed[edge]:
            if row not in used:
                output[edge] = row
                if try_match(k + 1, used | {row}):
                    return True
        output[edge] = -1
        return False

    assert try_match(0, set())
    assert len(set(output)) == len(output)
    return output


def odd_cycle_schedule(pairs, edges, cycle_indices):
    """Create an actual physical five-player six-row win after 5 swaps.

    The all-seat two-rank coverage guarantees Hall matching for all five:
    each edge has >=4 allowed rows. Failure would force all forbidden
    rows into the same TWO times, impossible because every original rank
    is represented at its own counting time and six different counting
    times occur across the ten ranks.
    """
    pairs = tuple(tuple(p) for p in pairs)
    edges = tuple(tuple(e) for e in edges)
    assert len(pairs) == 5
    assert len(set(v for pair in pairs for v in pair)) == 10
    assert set(v for pair in pairs for v in pair) == set(range(1, 11))
    assert len(edges) == 5
    selected = [Counter() for _ in range(5)]
    for u, v, x, y in edges:
        assert u != v and 0 <= u < 5 and 0 <= v < 5
        assert x in pairs[u] and y in pairs[v]
        selected[u][x] += 1
        selected[v][y] += 1
    # Crucial: a 3-cycle by itself is NOT sufficient. The H572
    # counterexample has such a cycle but leaves two seats inactive.
    # Every seat must send one card of EACH of its two original ranks.
    assert all(selected[s][rank] == 1
               for s, pair in enumerate(pairs) for rank in pair)
    assert odd_cycle_witness(pairs, edges, cycle_indices)

    allowed, time = available_rows(pairs, edges)
    assert min(map(len, allowed)) >= 4
    # Hall can fail among 5 sets only if their entire union has 4 members.
    # All ten ranks contribute forbidden times; these cover six distinct
    # counting rounds, not just two (formal proof in H573 report).
    assert len(set().union(*map(set, allowed))) >= 5
    rows_for_edges = find_rows(allowed)

    original = [[None] * 5 for _ in range(6)]
    for seat, (a, b) in enumerate(pairs):
        assert time[a] != time[b]
        original[time[a]][seat] = a
        original[time[b]][seat] = b
    for (u, v, x, y), row_number in zip(edges, rows_for_edges):
        assert original[row_number][u] in (None, x)
        assert original[row_number][v] in (None, y)
        original[row_number][u] = x
        original[row_number][v] = y

    for seat, (a, b) in enumerate(pairs):
        remaining = Counter({a: 3, b: 3})
        for row in original:
            if row[seat] is not None:
                remaining[row[seat]] -= 1
                assert remaining[row[seat]] >= 0
        for row in original:
            if row[seat] is None:
                chosen = next(x for x in (a, b) if remaining[x] > 0)
                row[seat] = chosen
                remaining[chosen] -= 1
        assert not +remaining
    assert all(len(set(row)) == 5 for row in original)

    after = [row.copy() for row in original]
    for (u, v, x, y), row_number in zip(edges, rows_for_edges):
        assert after[row_number][u] == x and after[row_number][v] == y
        after[row_number][u] = y
        after[row_number][v] = x
    assert all(Counter(a) == Counter(b) for a, b in zip(original, after))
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
            'exchange_rows': tuple(rows_for_edges),
            'allowed_rows': tuple(tuple(x) for x in allowed),
            'target': target, 'edges': edges}


def exact_census():
    parents = 945 * factorial(5)
    pentagons = parents * 12 * 2**5
    triangle_parallel = parents * 10 * 2**3
    copies = 3**10  # Ten ranks are each split into 2+1 cards, not 3! ways.
    new_pentagon = pentagons * copies
    new_triangle_parallel = triangle_parallel * copies
    previous = 525788739000
    denominator = factorial(30) // factorial(6)**5
    total = previous + new_pentagon + new_triangle_parallel
    probability = Fraction(total, denominator)
    assert (pentagons, triangle_parallel) == (43545600, 9072000)
    assert (new_pentagon, new_triangle_parallel) == (
        2571324134400, 535692528000)
    assert total == 3632805401400
    assert probability == Fraction(32035321, 12088837456696)
    return {'pentagon_rank_hand_matrices': pentagons,
            'triangle_parallel_rank_hand_matrices': triangle_parallel,
            'new_pentagon_physical_deals': new_pentagon,
            'new_triangle_parallel_physical_deals': new_triangle_parallel,
            'new_disjoint_physical_deals': new_pentagon + new_triangle_parallel,
            'previous_certified_deals': previous,
            'cumulative_certified_physical_deals': total,
            'total_possible_physical_deals': denominator,
            'exact_certified_probability': str(probability),
            'one_original_deal_in': 1/float(probability),
            'not_a_private_information_policy': True,
            'untouched_holdouts_used': False}


def audit_all_allowed_sets():
    """Check every rank matching x odd five-cycle x rank orientation."""
    verified = 0
    sizes = Counter()
    for pairs in matchings():
        for cycle in five_cycles():
            for bits in product((0, 1), repeat=5):
                edges = five_cycle_edges(pairs, cycle, bits)
                assert odd_cycle_witness(pairs, edges, range(5))
                allowed, _ = available_rows(pairs, edges)
                assert len(set().union(*map(set, allowed))) >= 5
                sizes[tuple(sorted(map(len, allowed)))] += 1
                verified += 1
    assert verified == 362880
    return {'five_cycle_hall_profiles_checked': verified,
            'allowed_row_size_profiles': {
                ','.join(map(str, key)): count
                for key, count in sorted(sizes.items())}}


def development_audit():
    rng = Random(20573122026)
    pairs_list = list(matchings())
    pentagons = list(five_cycles())
    trials = Counter()
    for _ in range(8000):
        pairs = rng.choice(pairs_list)
        if rng.randrange(2):
            cycle = rng.choice(pentagons)
            bits = tuple(rng.randrange(2) for _ in range(5))
            edges = five_cycle_edges(pairs, cycle, bits)
            odd_cycle_schedule(pairs, edges, range(5))
            trials['pentagon'] += 1
        else:
            triangle = tuple(sorted(rng.sample(range(5), 3)))
            bits = tuple(rng.randrange(2) for _ in range(3))
            edges = triangle_parallel_edges(pairs, triangle, bits)
            odd_cycle_schedule(pairs, edges, range(3))
            trials['triangle_plus_parallel'] += 1
    return {'physical_six_round_winners_checked': dict(trials),
            **exact_census()}


if __name__ == '__main__':
    print('H573_HALL ' + json.dumps(audit_all_allowed_sets(), sort_keys=True))
    print('H573_ORIGINAL ' + json.dumps(development_audit(), sort_keys=True))
