"""Independent construct-and-replay audit of PRE-EXISTING H586 universal theorem.

This is a skeptical crosscheck, not a newly discovered theorem or a legal
hidden-hand strategy. No imports from h579/h580/h586 and no private-policy use.
Uses SciPy only for a small *independent* rank-owner balanced assignment.
"""
from collections import Counter, defaultdict
from random import Random
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
from campaign_h586_prior_art_audit import (
    unique_words, greedy_blocks, independent_min_blocks,
)

FOUR_SHARP = (
    (1,3,5,6,7,8,9,10), (2,4,5,6,7,8,9,10),
    (1,1,2,2,5,7,9), (3,3,4,4,6,8,10),
)
FIVE_SHARP = (
    (1,1,2,2,3,7), (1,3,3,4,4,5), (4,5,5,6,6,8),
    (2,6,7,7,8,8), (9,9,9,10,10,10),
)
FIVE_STRESS = (
    (1,5,5,6,9,10), (3,4,8,9,10,10), (1,2,4,4,7,7),
    (1,5,6,6,8,9), (2,2,3,3,7,8),
)


def validate(hands):
    n = len(hands)
    assert n in (4,5)
    assert tuple(map(len,hands)) == ((8,8,7,7) if n==4 else (6,)*5)
    assert Counter(v for hand in hands for v in hand) == Counter({
        rank:3 for rank in range(1,11)})
    return n,11-n


def deal(n,seed):
    deck=[rank for rank in range(1,11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return tuple(tuple(deck[p::n]) for p in range(n))


def replay(hands,rows):
    n,R = validate(hands)
    assert len(rows)==R and all(len(row)==n for row in rows)
    remainder=[Counter(h) for h in hands]
    target=1
    for row in rows:
        for p,rank in enumerate(row):
            assert remainder[p][rank]>0
            remainder[p][rank]-=1
        counts=Counter(row)
        while target<=10 and counts[target]==1:
            target+=1
    assert [sum(h.values()) for h in remainder] == (
        [1,1,0,0] if n==4 else [0]*5)
    return target==11


def balanced_owners(hands):
    n,R=validate(hands)
    dim=10*n
    matrix=lil_matrix((10+n,dim))
    lo=[1.]*10+[2.]*n
    hi=[1.]*10+([3.]*n if n==4 else [2.]*n)
    available=np.zeros(dim)
    for r in range(10):
        for p in range(n):
            j=r*n+p
            matrix[r,j]=1
            matrix[10+p,j]=1
            if r+1 in hands[p]:
                available[j]=1
    solution=milp(c=np.zeros(dim),integrality=np.ones(dim),
                  bounds=Bounds(np.zeros(dim),available),
                  constraints=LinearConstraint(matrix.tocsr(),lo,hi))
    assert solution.status==0
    owners=tuple(next(p for p in range(n)
                      if solution.x[r*n+p]>.5) for r in range(10))
    assert all(2<=owners.count(p)<=(3 if n==4 else 2)
               for p in range(n))
    return owners


def chronological_times(owners,n):
    R=11-n
    blocks=[]
    for r,seat in enumerate(owners,1):
        if not blocks or len(blocks[-1])==3 or seat in [
                owner for rank,owner in blocks[-1]]:
            blocks.append([])
        blocks[-1].append((r,seat))
    assert len(blocks)<=R
    while len(blocks)<R:
        j=next(i for i,b in enumerate(blocks) if len(b)>1)
        blocks[j:j+1]=[blocks[j][:1],blocks[j][1:]]
    times=tuple(t for t,block in enumerate(blocks) for _ in block)
    assert len(times)==10 and max(Counter(times).values())<=3
    return times


def residue(hands,owners,times):
    remaining=[Counter(h) for h in hands]
    reserved=[set() for h in hands]
    for r,(p,t) in enumerate(zip(owners,times),1):
        assert t not in reserved[p] and remaining[p][r]>0
        remaining[p][r]-=1
        reserved[p].add(t)
    blocked=[]
    for p in range(len(hands)):
        forbidden=[times[r-1] for r in remaining[p].elements()]
        if len(set(forbidden))==1 and forbidden[0] not in reserved[p]:
            blocked.append((p,forbidden[0],len(forbidden)))
    return remaining,reserved,tuple(blocked)


def fill(hands,owners,times):
    n,R=validate(hands)
    remaining,reserved,bad=residue(hands,owners,times)
    assert not bad
    rows=[[None]*n for _ in range(R)]
    for r,(p,t) in enumerate(zip(owners,times),1):
        rows[t][p]=r
    for p in range(n):
        cards=list(remaining[p].elements())
        free=[t for t in range(R) if rows[t][p] is None]
        matched={}
        def augment(t,seen):
            for i,r in enumerate(cards):
                if i in seen or t==times[r-1]:
                    continue
                seen.add(i)
                if i not in matched or augment(matched[i],seen):
                    matched[i]=t
                    return True
            return False
        assert all(augment(t,set()) for t in free)
        for i,t in matched.items():
            rows[t][p]=cards[i]
    rows=tuple(tuple(row) for row in rows)
    assert replay(hands,rows)
    return rows


def independently_construct(hands,owners=None,times=None):
    n,R=validate(hands)
    owners=list(balanced_owners(hands) if owners is None else owners)
    times=chronological_times(owners,n) if times is None else tuple(times)
    initial_bad=residue(hands,owners,times)[2]
    transfers=[]
    for _ in range(n+1):
        remainder,reserved,bad=residue(hands,owners,times)
        if not bad:
            break
        p,t,count=bad[0]
        assert count>=4
        rank=next(r for r in remainder[p]
                  if remainder[p][r]>0 and times[r-1]==t)
        donor=owners[rank-1]
        assert donor!=p
        owners[rank-1]=p
        after=residue(hands,owners,times)[2]
        assert len(after)<len(bad)
        transfers.append((rank,donor,p))
    else:
        raise AssertionError('H586 strict descent failed')
    rows=fill(hands,owners,times)
    return {'initial_bad':initial_bad,'transfers':tuple(transfers),'rows':rows}


def audit():
    expected={
        (3,3,2,2):{4:14272,5:9728,6:1176,7:24},
        (2,2,2,2,2):{4:92640,5:20400,6:360},
    }
    for quotas,distribution in expected.items():
        hist=Counter()
        for word in unique_words(quotas):
            g=greedy_blocks(word)
            assert g==independent_min_blocks(word)
            hist[g]+=1
        assert dict(hist)==distribution
        print('WORD_LEMMA',quotas,dict(sorted(hist.items())),flush=True)

    cases=(
        (FOUR_SHARP,(0,1,0,1,2,3,2,3,2,3),
         (0,0,1,1,2,2,3,4,5,6),2),
        (FIVE_SHARP,(1,3,0,2,1,3,0,2,4,4),
         (0,0,1,1,2,2,3,3,4,5),4),
    )
    for hands,owners,times,expected_bad in cases:
        a=independently_construct(hands,owners,times)
        assert len(a['initial_bad'])==expected_bad
        assert replay(hands,a['rows'])
        print('SHARP',len(hands),'bad',expected_bad,
              'transfers',len(a['transfers']),flush=True)
    counts=defaultdict(Counter)
    for n,starts in ((4,(20589100000,20589200000)),
                     (5,(20589300000,20589400000))):
        for start in starts:
            for offset in range(75):
                hands=deal(n,start+offset)
                result=independently_construct(hands)
                assert replay(hands,result['rows'])
                counts[n][len(result['transfers'])]+=1
        print('ORIGINAL',n,'physical_wins',sum(counts[n].values()),
              'repair_histogram',dict(counts[n]),flush=True)
    assert replay(FIVE_STRESS,independently_construct(FIVE_STRESS)['rows'])
    print('PRIOR_ART_INDEPENDENT_AUDIT_PASS',flush=True)


if __name__=='__main__':
    audit()
