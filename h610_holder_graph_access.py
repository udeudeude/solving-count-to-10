"""H610: exhaustive finite holder-graph and public binary permission mathematics.

This is an exact *restricted one-shot* seat authorization game, NOT a
full physical Count to 10 win oracle or an allowed hidden-hand view.
"""
import argparse
import json
from itertools import combinations


def pairs(n):
    assert n >= 2
    return tuple(combinations(range(n), 2))


def success_count(n, authorization_mask, feasible_edges=None):
    """Number of pairs with exactly one authorized holder."""
    assert 0 <= authorization_mask < (1 << n)
    edges = pairs(n) if feasible_edges is None else tuple(feasible_edges)
    assert all(0 <= i < j < n for i,j in edges)
    return sum(bool(authorization_mask & (1 << i)) !=
               bool(authorization_mask & (1 << j)) for i,j in edges)


def brute_optimum(n, feasible_edges=None):
    edges = pairs(n) if feasible_edges is None else tuple(feasible_edges)
    scored = ((success_count(n, m, edges),m) for m in range(1 << n))
    best = max(v for v,m in scored)
    return best, tuple(m for m in range(1 << n)
                       if success_count(n,m,edges)==best)


def graph_coloring(n, feasible_edges):
    """Construct proper two-coloring or return None on odd cycle."""
    edges = tuple(feasible_edges)
    neighbors = [[] for _ in range(n)]
    for i,j in edges:
        if not 0 <= i < j < n:
            raise ValueError("invalid holder-pair graph edge")
        neighbors[i].append(j)
        neighbors[j].append(i)
    colors = [-1]*n
    for root in range(n):
        if colors[root] != -1:
            continue
        colors[root] = 0
        queue = [root]
        for i in queue:
            for j in neighbors[i]:
                if colors[j] == -1:
                    colors[j] = 1-colors[i]
                    queue.append(j)
                elif colors[j] == colors[i]:
                    return None
    mask = sum(c<<i for i,c in enumerate(colors))
    assert success_count(n,mask,edges)==len(edges)
    return mask


def original_primary_exact(n):
    """Exhaust ALL 2^n public permission masks for n=4,5,6."""
    if n not in (4,5,6):
        raise ValueError("primary one-card STANDARD player counts only")
    es = pairs(n)
    best,masks = brute_optimum(n,es)
    sharp = (n*n)//4
    assert best == sharp
    assert len(masks)>0
    assert graph_coloring(n,es) is None
    # H609 uses seat+target+penultimate_history_length parity.
    # This is a balanced partition for all primary counts.
    histlen = {4:5,5:4,6:3}[n]
    target = 6
    parity = sum((1<<i) for i in range(n)
                 if (i+target+histlen)%2==0)
    assert success_count(n,parity,es)==best
    return dict(players=n,feasible_pairs=len(es),
                exact_optimal_success_pairs=best,
                success_fraction=f"{best}/{len(es)}",
                legal_static_parity_reaches_optimum=True,
                exact_optimal_masks=len(masks),
                strict_no_guarantee=(best<len(es)),
                scope="static public permission for split distinct owners; not full game")


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",required=True,type=int,choices=(4,5,6))
    args=ap.parse_args()
    print("H610_COMPLETE "+json.dumps(original_primary_exact(args.players),
                                     sort_keys=True),flush=True)
