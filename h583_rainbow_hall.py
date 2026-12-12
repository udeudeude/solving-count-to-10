"""H583: FIVE STANDARD full-rank-covered but globally incompatible local reservations.
This is an omniscient OFFLINE certificate analysis, never a playable policy.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb

WITNESS = (
    (6,7,7,8,9,9), (5,5,6,6,10,10), (2,2,3,3,4,5),
    (4,4,7,8,8,9), (1,1,1,2,3,10))
WINNING_ROWS = (
    (6,5,2,4,1), (7,10,2,7,1), (9,10,3,8,1),
    (9,5,3,4,2), (7,6,4,8,3), (8,6,5,9,10))

def eligible_pairs(hand):
    c=Counter(hand)
    return tuple((a,b) for a,b in combinations(sorted(c),2)
                 if all(sum(c[r]-(r==a)-(r==b) for r in range(t,t+3))<=3
                        for t in range(1,9)))

def colorful_matching(options):
    states={0:()}
    for pairs in options:
        following={}
        for used,choices in states.items():
            for a,b in pairs:
                bit=(1<<(a-1))|(1<<(b-1))
                if not used&bit:
                    following.setdefault(used|bit,choices+((a,b),))
        states=following
    return states.get((1<<10)-1)

def verify_witness():
    assert Counter(r for h in WITNESS for r in h)==Counter({r:3 for r in range(1,11)})
    opts=tuple(eligible_pairs(h) for h in WITNESS)
    assert tuple(map(len,opts))==(3,3,3,6,3)
    assert {r for seat in opts for ab in seat for r in ab}==set(range(1,11))
    s=(0,2,3,4)
    union={r for i in s for ab in opts[i] for r in ab}
    assert union=={1,2,3,4,7,8,9}
    assert colorful_matching(opts) is None
    # Each menu is a full clique of admissible ranks, so the obstruction
    # is a pure rank-capacity Hall cut rather than a forbidden pairing.
    assert all(set(menu)==set(combinations(sorted({r for ab in menu for r in ab}),2))
               for menu in opts)
    remain=list(map(Counter,WITNESS))
    target=1;progress=[]
    for row in WINNING_ROWS:
        occurrences=Counter(row)
        for seat,rank in enumerate(row):
            assert remain[seat][rank]>0
            remain[seat][rank]-=1
        while target<=10 and occurrences[target]==1:target+=1
        progress.append(target)
    assert progress==[3,3,4,6,9,11]
    return {'menus':tuple(map(len,opts)), 'hall_seats':s,
            'hall_union':tuple(sorted(union)), 'targets':tuple(progress)}

def profile_atlas():
    """Exact all-4455 numerical and all-593775 physical six-card hand census."""
    menu_hist=Counter();physical_hist=Counter();missing_hist=Counter()
    for hand in combinations_with_replacement(range(1,11),6):
        c=Counter(hand)
        if max(c.values())>3:continue
        pairs=set(eligible_pairs(hand))
        eligible=sorted({r for ab in pairs for r in ab})
        missing=len(list(combinations(eligible,2)))-len(pairs)
        assert 0<=missing<=3
        weight=1
        for copies in c.values():weight*=comb(3,copies)
        menu_hist[len(pairs)]+=1
        physical_hist[len(pairs)]+=weight
        missing_hist[missing]+=1
    assert sum(menu_hist.values())==4455
    assert sum(physical_hist.values())==comb(30,6)
    return {'profiles':dict(sorted(menu_hist.items())),
            'physical':dict(sorted(physical_hist.items())),
            'missing_edges':dict(sorted(missing_hist.items()))}

def one_swap_census():
    """Enumerate unique reciprocal exchanges from the physical witness."""
    seen=set();out=Counter()
    for a,b in combinations(range(5),2):
        for x in set(WITNESS[a]):
            for y in set(WITNESS[b]):
                if x==y:continue
                hands=[list(h) for h in WITNESS]
                hands[a].remove(x);hands[a].append(y)
                hands[b].remove(y);hands[b].append(x)
                state=tuple(tuple(sorted(h)) for h in hands)
                if state in seen:continue
                seen.add(state)
                opts=[eligible_pairs(h) for h in state]
                cover={r for m in opts for ab in m for r in ab}
                out[(colorful_matching(opts) is not None,len(cover),min(map(len,opts)))]+=1
    assert len(seen)==135
    return dict(out)

if __name__=='__main__':
    print('WITNESS',verify_witness())
    print('ATLAS',profile_atlas())
    print('NEIGHBORS',one_swap_census())
