"""H575: exhaustive SIX-swap FIVE perfect-information winners.

Offline existence theorem only, NOT a legal hidden-hand strategy.
"""
from itertools import combinations, product
from collections import Counter

E = list(combinations(range(5), 2))
G = [tuple(es) for es in combinations(E, 6)
     if sorted(Counter(s for e in es for s in e).values()) == [2,2,2,3,3]]


def matchings(values=tuple(range(1, 11))):
    if not values:
        yield ()
        return
    a = values[0]
    for i in range(1, len(values)):
        for rem in matchings(values[1:i] + values[i+1:]):
            yield ((a, values[i]),) + rem


def cuts_for(pairs):
    """Finite exhaustive balanced-cut lemma for each of the 945 pairings."""
    for pattern in ((1,1,2,2,2,2), (1,1,1,2,2,3)):
        for cuts in combinations(range(1, 10), 5):
            sizes = sorted(b-a for a,b in zip((0,)+cuts, cuts+(10,)))
            if tuple(sizes) != pattern:
                continue
            if all(any(a <= c < b for c in cuts) for a,b in pairs):
                return cuts
    raise AssertionError("No balanced cut for " + str(pairs))


def choices(graph, pairs):
    """All 288 legal source-rank selections for each six-edge graph."""
    inc = {s: [] for s in range(5)}
    for k, (u,v) in enumerate(graph):
        inc[u].append(k)
        inc[v].append(k)
    options = []
    for s in range(5):
        q = len(inc[s])
        x = [b for b in product((0,1), repeat=q)
             if sorted(Counter(b).values()) == ([1,1] if q == 2 else [1,2])]
        options.append([(inc[s], b) for b in x])
    for selects in product(*options):
        rank_src = {}
        for s, (edge_indices, bits) in enumerate(selects):
            for e,b in zip(edge_indices,bits):
                rank_src[s,e] = pairs[s][b]
        yield tuple((u,v,rank_src[u,k],rank_src[v,k])
                    for k,(u,v) in enumerate(graph))


def allowed(pairs,edges,cuts):
    t = {r: sum(r > x for x in cuts) for r in range(1,11)}
    assert all(t[a] != t[b] for a,b in pairs)
    return [tuple(q for q in range(6)
                  if q != t[(set(pairs[u])-{x}).pop()]
                  and q != t[(set(pairs[v])-{y}).pop()])
            for u,v,x,y in edges], t


def hall(sets):
    for k in range(1,7):
        for ids in combinations(range(6),k):
            if len(set().union(*(sets[e] for e in ids))) < k:
                return False
    return True


def match(sets):
    dp = {0: ()}
    for a in sets:
        nd = {mask | (1<<v): chosen+(v,)
              for mask,chosen in dp.items() for v in a
              if not (mask>>v)&1}
        if not nd:
            return None
        dp = nd
    return next(iter(dp.values()))


def construct(pairs, edges, cuts):
    """Return physical six-round victory, exchanging the exact selected cards."""
    assert len(pairs)==5 and sorted(r for pair in pairs for r in pair)==list(range(1,11))
    assert len(edges)==6
    assert tuple(sorted(tuple(sorted((u,v))) for u,v,_,_ in edges)) in G
    selected = [Counter() for _ in range(5)]
    for u,v,x,y in edges:
        assert u<v and x in pairs[u] and y in pairs[v]
        selected[u][x] += 1
        selected[v][y] += 1
    assert all(1 <= selected[seat][rank] <= 2
               for seat in range(5) for rank in pairs[seat])
    a,t = allowed(pairs,edges,cuts)
    ts = match(a)
    if ts is None:
        return None
    rows = [[None]*5 for _ in range(6)]
    for s,(x,y) in enumerate(pairs):
        rows[t[x]][s] = x
        rows[t[y]][s] = y
    for (u,v,x,y), row in zip(edges,ts):
        assert rows[row][u] in (None,x) and rows[row][v] in (None,y)
        rows[row][u] = x
        rows[row][v] = y
    for s,(x,y) in enumerate(pairs):
        stock = Counter({x:3,y:3})
        for row in rows:
            if row[s] is not None:
                stock[row[s]] -= 1
        assert min(stock.values()) >= 0
        for row in rows:
            if row[s] is None:
                r = next(r for r in (x,y) if stock[r])
                stock[r] -= 1
                row[s] = r
        assert not +stock
    old = tuple(tuple(row) for row in rows)
    for (u,v,x,y), row in zip(edges,ts):
        assert rows[row][u] == x and rows[row][v] == y
        rows[row][u],rows[row][v] = y,x
        assert Counter(rows[row]) == Counter(old[row])
    out = tuple(tuple(row[s] for row in rows) for s in range(5))
    cnt = 1
    for row in rows:
        c = Counter(row)
        while cnt <= 10 and c[cnt] == 1:
            cnt += 1
    assert cnt == 11
    return out,rows,ts


def inverse_options(hands):
    """Reconstruct all possible pure-monopoly parents from a resulting deal."""
    profiles = [Counter(h) for h in hands]
    triples = [r for r in range(1,11)
               if sorted(c[r] for c in profiles if c[r]) == [1,1,1]]
    centers = [s for s,c in enumerate(profiles)
               if sorted(c.values()) == [1,1,1,1,2]]
    if len(triples) != 2 or len(centers) != 2:
        return []
    rec = {}
    for r in range(1,11):
        if r in triples:
            continue
        source = [s for s,c in enumerate(profiles) if c[r] == 2]
        receiver = [s for s,c in enumerate(profiles) if c[r] == 1]
        if len(source) != 1 or len(receiver) != 1:
            return []
        rec[r] = (source[0],receiver[0])
    out = []
    for p in (tuple(triples),tuple(reversed(triples))):
        proposed = rec.copy()
        valid = True
        for s,r in zip(centers,p):
            if profiles[s][r] != 1:
                valid = False
                break
            receivers = [v for v,c in enumerate(profiles) if c[r] and v != s]
            if len(receivers) != 2:
                valid = False
                break
            proposed[r] = [(s,v) for v in receivers]
        if not valid:
            continue
        outgoing = Counter()
        for r,item in proposed.items():
            for u,v in (item if isinstance(item,list) else [item]):
                outgoing[u,v] += 1
        eds = []
        for u in range(5):
            for v in range(u+1,5):
                if outgoing[u,v] != outgoing[v,u] or outgoing[u,v] > 1:
                    valid = False
                if outgoing[u,v]:
                    eds.append((u,v))
        if valid and len(eds)==6 and tuple(eds) in G:
            out.append((tuple(zip(centers,p)),tuple(eds)))
    return out


def census():
    from math import factorial
    from fractions import Fraction
    graph_count = len(G)
    per_parent = graph_count * 6**2 * 2**3
    # Ambiguity iff the two degree-three centers form a triangle with
    # a common neighbor and both send their doubled ranks on its two edges.
    graphs_with_connected_centers = 60
    ambiguous_per_parent = graphs_with_connected_centers * (2*2*2**3)
    assert (graph_count,per_parent,ambiguous_per_parent)==(70,20160,1920)
    parent_matrices = 945 * factorial(5)
    representations = parent_matrices * per_parent
    unique_matrices = representations - parent_matrices*ambiguous_per_parent//2
    physical_per_matrix = factorial(3)**2 * 3**8
    physical_new = unique_matrices * physical_per_matrix
    old = 55059288089400
    sample_space = factorial(30)//factorial(6)**5
    assert (representations,unique_matrices,physical_new)==(2286144000,2177280000,514264826880000)
    return dict(graphs=graph_count,orientations_per_graph=288,
                original_parent_matrices=parent_matrices,
                representations=representations,
                ambiguous_representations=parent_matrices*ambiguous_per_parent,
                distinct_rank_hand_matrices=unique_matrices,
                physical_original_deals_per_matrix=physical_per_matrix,
                new_distinct_physical_deals=physical_new,
                total_certified_five_physical_deals=old+physical_new,
                exact_certified_fraction=str(Fraction(old+physical_new,sample_space)))


def development_audit(sample=3000):
    from random import Random
    cuts_hist = Counter()
    parents = list(matchings())
    assert len(parents)==945
    for parent in parents:
        cuts = cuts_for(parent)
        sizes = sorted(b-a for a,b in zip((0,)+cuts,cuts+(10,)))
        cuts_hist[tuple(sizes)] += 1
    assert cuts_hist == {(1,1,2,2,2,2):936,(1,1,1,2,2,3):9}
    rng = Random(2057512026)
    audited = 0
    parent = ((1,2),(3,4),(5,6),(7,8),(9,10))
    cuts = cuts_for(parent)
    multiplicity = Counter()
    outcomes = set()
    for graph in G:
        for ed in choices(graph,parent):
            solution = construct(parent,ed,cuts)
            assert solution is not None
            hands,rows,_ = solution
            normalized = tuple(tuple(sorted(hand)) for hand in hands)
            assert normalized not in outcomes
            outcomes.add(normalized)
            multiplicity[len(inverse_options(hands))] += 1
            audited += 1
    assert audited==20160
    assert multiplicity=={1:18240,2:1920}
    for _ in range(sample):
        parent = rng.choice(parents)
        graph = rng.choice(G)
        ed = rng.choice(tuple(choices(graph,parent)))
        assert construct(parent,ed,cuts_for(parent)) is not None
    return dict(census=census(),cuts_histogram={str(k):v for k,v in cuts_hist.items()},
                exhaustive_one_parent_successes=audited,
                inverse_uniqueness=dict(multiplicity),
                randomized_parent_successes=sample)


if __name__=='__main__':
    import sys,json
    n = int(sys.argv[1]) if len(sys.argv)>1 else 3000
    print('H575_FULL '+json.dumps(development_audit(n),sort_keys=True))
