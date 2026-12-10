"""H436: exact rank-only two-row public capacity theorem, FIVE/SIX.

Without who-owns-which-card data, publicly known rank multiplicities alone
cannot rule out a two-round schedule unless a required rank is extinct.
This is an abstract rank-only proof, NOT a legal distributed game policy.
"""
from itertools import product


def possible_public_cuts(players, target, remaining):
    if players not in (5, 6) or not 1 <= target <= 10:
        raise ValueError("FIVE/SIX only, unfinished target 1..10")
    if len(remaining) != 10 or any(
            not isinstance(x, int) or not 0 <= x <= 3 for x in remaining):
        raise ValueError("Remaining rank multiplicities must lie in 0..3")
    if sum(remaining) != 2*players:
        raise ValueError("Two physical cards per seat must remain")
    if any(remaining[r-1] == 0 for r in range(target, 11)):
        return ()
    obsolete = sum(remaining[:target-1])
    return tuple(c for c in range(target-1,11)
                 if players-obsolete <=
                 (c-target+1 + sum(remaining[r-1]-1 for r in range(c+1,11)))
                 <= players)


def make_rank_only_rows(players, target, remaining, cut):
    """Construct rows preserving every copy; IGNORE actual secret seat holdings."""
    if cut not in possible_public_cuts(players,target,remaining):
        raise ValueError("Cut impossible by public rank capacities")
    first, last = [], []
    for v in range(target,11):
        k = remaining[v-1]
        if v <= cut:
            first.append(v)
            last.extend([v]*(k-1))
        else:
            first.extend([v]*(k-1))
            last.append(v)
    obsolete = [v for v in range(1,target) for _ in range(remaining[v-1])]
    fill = players-len(first)
    first.extend(obsolete[:fill])
    last.extend(obsolete[fill:])
    assert len(first) == len(last) == players
    assert all(first.count(v) == 1 for v in range(target,cut+1))
    assert all(last.count(v) == 1 for v in range(cut+1,11))
    assert all(first.count(v)+last.count(v)==remaining[v-1] for v in range(1,11))
    return tuple(first),tuple(last)


def exhaustive_rank_only_census(players):
    """Enumerate all needed-rank 1..3 multiplicity vectors with legal totals."""
    if players not in (5,6):raise ValueError("FIVE/SIX")
    checks=0
    for target in range(1,11):
        for needed in product((1,2,3),repeat=11-target):
            obsolete=2*players-sum(needed)
            if not 0 <= obsolete <= 3*(target-1):
                continue
            # Every other obsolete allocation yields identical A(c).
            prefix=[]
            while obsolete:
                x=min(3,obsolete)
                prefix.append(x)
                obsolete-=x
            prefix.extend([0]*(target-1-len(prefix)))
            remaining=tuple(prefix)+needed
            cuts=possible_public_cuts(players,target,remaining)
            assert cuts,(players,target,remaining)
            make_rank_only_rows(players,target,remaining,cuts[0])
            checks+=1
    return checks


if __name__=="__main__":
    for n in (5,6):
        print("H436_EXACT",n,exhaustive_rank_only_census(n))
