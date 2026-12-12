"""H578: all simple reciprocal exchanges preserve an open-hand FIVE win.

Starting from ANY five-player pure-monopoly initial deal, any simple graph
of reciprocal card-owner swaps (one exchange per pair of seats) is safe if
no seat sends more than two of either original rank. Ten possible edges
suffice: complete the graph, schedule K5, and omit fictitious swaps.
This is an OFFLINE FULL-INFORMATION existence proof, NOT a legal policy.
"""
from collections import Counter
from itertools import combinations
from random import Random

SEATS = range(5)
EDGES = tuple(combinations(SEATS, 2))


def cuts_for(pairs):
    assert sorted(r for pair in pairs for r in pair) == list(range(1, 11))
    for mask in range(512):
        if mask.bit_count() == 5 and all(
            any(mask & (1 << (gap-1)) for gap in range(a,b))
            for a,b in pairs
        ):
            return mask
    raise AssertionError("No six-row chronological cut")


def times_for(pairs):
    mask = cuts_for(pairs)
    return {r:(mask & ((1 << (r-1))-1)).bit_count() for r in range(1,11)}


def complete_graph(pairs, swaps):
    """Complete each player's outgoing rank counts to exactly 2+2."""
    pairs = tuple(tuple(sorted(p)) for p in pairs)
    assert sorted(r for pair in pairs for r in pair) == list(range(1,11))
    given = {}
    counts = [Counter() for _ in SEATS]
    for u,v,x,y in swaps:
        assert 0 <= u < v < 5 and (u,v) not in given
        assert x in pairs[u] and y in pairs[v]
        given[u,v] = (x,y)
        counts[u][x] += 1
        counts[v][y] += 1
    assert all(counts[s][r] <= 2 for s in SEATS for r in pairs[s])
    needed = [Counter({a:2-counts[s][a], b:2-counts[s][b]})
              for s,(a,b) in enumerate(pairs)]
    full = []
    for u,v in EDGES:
        if (u,v) in given:
            x,y = given[u,v]
        else:
            x = next(r for r in pairs[u] if needed[u][r] > 0)
            y = next(r for r in pairs[v] if needed[v][r] > 0)
            needed[u][x] -= 1
            needed[v][y] -= 1
        full.append((u,v,x,y))
    assert all(needed[s][r] == 0 for s in SEATS for r in pairs[s])
    return tuple(full)


def row_appointments(pairs, full):
    """Independent constrained six-row K5 edge coloring by exact search."""
    assert tuple((u,v) for u,v,_,_ in full) == EDGES
    times = times_for(pairs)
    allowed = []
    for u,v,x,y in full:
        other_u = next(r for r in pairs[u] if r != x)
        other_v = next(r for r in pairs[v] if r != y)
        allowed.append(set(range(6)) - {times[other_u],times[other_v]})
    assert all(len(t) >= 4 for t in allowed)
    conflict = [tuple(j for j,e in enumerate(EDGES)
                      if i != j and set(e) & set(EDGES[i]))
                for i in range(10)]
    chosen = [None]*10
    def search(remaining):
        if not remaining:
            return True
        candidates = []
        for i in remaining:
            used = {chosen[j] for j in conflict[i] if chosen[j] is not None}
            possible = allowed[i] - used
            if not possible:
                return False
            candidates.append((len(possible),i,possible))
        _,i,possible = min(candidates,key=lambda x:(x[0],x[1]))
        for t in sorted(possible):
            chosen[i] = t
            if search(remaining-{i}):
                return True
        chosen[i] = None
        return False
    assert search(set(range(10))), "Counterexample to 7,348,320-case atlas"
    return tuple(chosen),times


def construct(pairs, original_swaps):
    """Return ordinary FIVE original hands, six full legal winning rows, times."""
    pairs = tuple(tuple(sorted(p)) for p in pairs)
    original_swaps = tuple(sorted(original_swaps))
    full = complete_graph(pairs,original_swaps)
    appointments,times = row_appointments(pairs,full)
    rows = [[None]*5 for _ in range(6)]
    for s,(a,b) in enumerate(pairs):
        rows[times[a]][s] = a
        rows[times[b]][s] = b
    for (u,v,x,y),t in zip(full,appointments):
        assert rows[t][u] in (None,x) and rows[t][v] in (None,y)
        rows[t][u],rows[t][v] = x,y
    for s,(a,b) in enumerate(pairs):
        remaining = Counter({a:3,b:3})
        for row in rows:
            if row[s] is not None:
                remaining[row[s]] -= 1
        assert min(remaining.values()) >= 0
        for row in rows:
            if row[s] is None:
                r = next(r for r in (a,b) if remaining[r]>0)
                row[s]=r
                remaining[r]-=1
        assert all(n==0 for n in remaining.values())
    parent_row_multisets = [Counter(row) for row in rows]
    assert all(len(set(row))==5 for row in rows)
    for u,v,x,y in original_swaps:
        t=appointments[EDGES.index((u,v))]
        assert (rows[t][u],rows[t][v]) == (x,y)
        rows[t][u],rows[t][v] = y,x
    assert parent_row_multisets == [Counter(row) for row in rows]
    hands = tuple(tuple(sorted(row[s] for row in rows)) for s in SEATS)
    expected = [Counter({a:3,b:3}) for a,b in pairs]
    for u,v,x,y in original_swaps:
        expected[u][x]-=1;expected[v][y]-=1
        expected[u][y]+=1;expected[v][x]+=1
    assert tuple(Counter(h) for h in hands) == tuple(expected)
    assert all(len(h)==6 for h in hands)
    target=1
    for row in rows:
        seen=Counter(row)
        while target<=10 and seen[target]==1:
            target+=1
    assert target==11
    return hands,tuple(tuple(row) for row in rows),appointments


def trials(n=3000,offset=0):
    rng=Random(57812000+offset)
    for _ in range(n):
        ranks=list(range(1,11))
        rng.shuffle(ranks)
        pairs=tuple(tuple(sorted(ranks[2*i:2*i+2])) for i in SEATS)
        graph=tuple(sorted(rng.sample(EDGES,rng.randrange(11))))
        selected={}
        for s in SEATS:
            incidents=[e for e in graph if s in e]
            values=[pairs[s][0]]*2+[pairs[s][1]]*2
            rng.shuffle(values)
            for e,r in zip(incidents,values):
                selected[s,e]=r
        swaps=tuple((u,v,selected[u,(u,v)],selected[v,(u,v)])
                    for u,v in graph)
        construct(pairs,swaps)
    return {"sampled_full_deal_wins":n,"seed_offset":offset}


if __name__=="__main__":
    import argparse,json
    p=argparse.ArgumentParser()
    p.add_argument("--trials",type=int,default=3000)
    p.add_argument("--offset",type=int,default=0)
    args=p.parse_args()
    print("H578_PHYSICAL",json.dumps(trials(args.trials,args.offset)))
