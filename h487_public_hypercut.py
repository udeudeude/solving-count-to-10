"""H487: exact small public posterior hypergraph-cut terminal role optimizer.

Inputs must be a common posterior constructed ONLY from PUBLIC attributed
plays and a likelihood model of the actual earlier preagreed policy. No
hidden player hand is an input. This does NOT itself construct that posterior.
"""
from itertools import combinations


def value(n, active, edge_weights, triple_weights):
    s=frozenset(active)
    if n not in (5,6) or not s.issubset(range(n)):
        raise ValueError("five/six equal-card terminal geometry only")
    total=0.0
    for edge,w in edge_weights.items():
        if len(edge)!=2 or len(set(edge))!=2 or not set(edge).issubset(range(n)) or w<0:
            raise ValueError("invalid two-singleton posterior weight")
        if len(s.intersection(edge))==1:
            total+=w
    for edge,w in triple_weights.items():
        if len(edge)!=3 or len(set(edge))!=3 or not set(edge).issubset(range(n)) or w<0:
            raise ValueError("invalid three-singleton posterior weight")
        if 0<len(s.intersection(edge))<3:
            total+=w
    return total


def solve(n, edge_weights, triple_weights):
    """Exact 2^(n-1) complement-reduced coalition enumeration.

    Any coalition and its complement have identical split-singleton payoff.
    Keep seat 0 eager to select one of each symmetric pair. With equal
    winning mass, prefer near-balanced membership and a stable mask.
    """
    if n not in (5,6):
        raise ValueError("five/six only")
    best=None
    for rest in range(1<<(n-1)):
        eager=frozenset((0,)+tuple(i for i in range(1,n) if rest>>(i-1)&1))
        score=value(n,eager,edge_weights,triple_weights)
        ranking=(score,-abs(len(eager)-n/2),-rest)
        if best is None or ranking>best[0]:
            best=(ranking,eager)
    return {"coalition":tuple(sorted(best[1])),
            "winning_mass":best[0][0],"evaluated":1<<(n-1)}


def singleton_winner(n, owner_set, eager_set):
    """Independently simulate two physical rows for singleton-ten owners."""
    hands=[[10,1] if i in owner_set else [1,1] for i in range(n)]
    for r in range(2):
        selected=[]
        for i,hand in enumerate(hands):
            selected.append(10 if r==0 and i in eager_set and 10 in hand
                            else min(hand))
        for hand,v in zip(hands,selected):
            hand.remove(v)
        if selected.count(10)==1:
            return True
    return False


if __name__=="__main__":
    for n in (5,6):
        p={e:1 for e in combinations(range(n),2)}
        t={e:1 for e in combinations(range(n),3)}
        print(n,solve(n,p,t))
