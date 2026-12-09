"""H327: exact no-claim public group-test geometry, STANDARD 4/5/6.

One target was publicly spent; two physical copies remain. With an elected
sole owner plus private two-copy monopoly override, a ZERO-target round
proves that owner has no target, and target copies are held by TWO DISTINCT
other players. Later distinct nominations are negative-elimination probes.
This is public history inference, NOT access to true hidden hands.
Null probabilities are uniform residual-slot assignments, not the actual
policy-conditioned posterior.
"""
from itertools import combinations

SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}


def stage_sizes(players, prior_rounds):
    if players not in SIZES or prior_rounds not in (1,2):
        raise ValueError("only STANDARD 4/5/6 after one/two rounds")
    return tuple(v-prior_rounds for v in SIZES[players])


def exact_counts(sizes, owner, excluded=(), next_owner=None):
    if min(sizes)<2 or not 0<=owner<len(sizes):
        raise ValueError("every active player needs an alternate physical card")
    excluded=set(excluded)|{owner}
    if any(not 0<=i<len(sizes) for i in excluded):
        raise ValueError("invalid failed owner")
    seats=[i for i in range(len(sizes)) if i not in excluded]
    den=sum(sizes[i]*sizes[j] for i,j in combinations(seats,2))
    if next_owner is None:
        return den
    if next_owner not in seats:
        raise ValueError("cannot nominate excluded owner")
    num=sizes[next_owner]*sum(sizes[j] for j in seats if j!=next_owner)
    return den,num


def independent_enumeration(sizes,owner,excluded=(),next_owner=None):
    """Enumerate distinguishable residual slots, not seat-pair formulae."""
    slots=[seat for seat,size in enumerate(sizes) for _ in range(size)]
    excluded=set(excluded)|{owner}
    den=num=0
    for a,b in combinations(range(len(slots)),2):
        i,j=slots[a],slots[b]
        if i==j or i in excluded or j in excluded:
            continue
        den+=1
        num+=int(next_owner is not None and next_owner in (i,j))
    return (den,num) if next_owner is not None else den


def verify():
    rows=[]
    for players in (4,5,6):
        for rounds in (1,2):
            sizes=stage_sizes(players,rounds)
            for owner in range(players):
                assert exact_counts(sizes,owner)==independent_enumeration(sizes,owner)
                for nxt in range(players):
                    if nxt==owner: continue
                    formula=exact_counts(sizes,owner,next_owner=nxt)
                    exhaustive=independent_enumeration(sizes,owner,next_owner=nxt)
                    assert formula==exhaustive and 0<formula[1]<formula[0]
                    rows.append((players,rounds,owner,nxt,*formula))
                order=[i for i in range(players) if i!=owner]
                for fails in range(players-2):
                    rejected=tuple(order[:fails])
                    calc=exact_counts(sizes,owner,rejected,next_owner=order[fails])
                    brute=independent_enumeration(sizes,owner,rejected,next_owner=order[fails])
                    assert calc==brute and 0<calc[1]<=calc[0]
                assert exact_counts(sizes,owner,order[:players-2])==0
    for key,expect in {
        (4,1,0,1):(120,84),
        (4,1,0,2):(120,78),
        (5,1,0,1):(150,75),
        (6,1,0,1):(160,64),
        (6,2,0,1):(90,36),
    }.items():
        p,r,o,nxt=key
        assert exact_counts(stage_sizes(p,r),o,next_owner=nxt)==expect
    assert len(rows)==124
    return rows


if __name__=="__main__":
    rows=verify()
    print("H327_EXACT",len(rows),"independently counted owner-pair cases",flush=True)
    for p,r,o,nxt,den,num in rows:
        if r==1 and o==0 and nxt==1:
            print("H327_NEXT_CLAIM",p,num,den,flush=True)
