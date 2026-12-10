"""H422: independent constructive counterexamples to myopic target preemption.

All full original thirty-card hands, publicly attributable prefix rows,
seventh-round FOUR geometry, and exact physical win conditions are checked.
These are existence proofs, NOT observed champion transcripts.
"""
from collections import Counter
from itertools import product

RESIDUAL={
  4:((8,9,9),(10,2,7),(9,4),(5,6)),
  5:((8,9),(9,1),(10,2),(3,4),(5,6)),
  6:((8,9),(9,1),(10,2),(3,4),(5,6),(7,7)),
}
PUBLIC={
  4:((1,2,3,4),(5,6,7,10),(8,8,1,1),(2,3,4,5),(3,6,7,10)),
  5:((1,2,3,4,5),(6,7,8,8,9),(1,2,3,4,5),(6,7,7,10,10)),
  6:((1,2,3,4,5,6),(7,8,8,10,10,9),(1,2,3,4,5,6)),
}
OLD={
  4:(9,2,4,5),
  5:(9,1,2,3,5),
  6:(9,1,2,3,5,7),
}

def advance(target,actions):
    counts=Counter(actions)
    while target<=10 and counts[target]==1:
        target+=1
    return target

def winning_tail(n,target,hands,penultimate):
    if any(v not in h for v,h in zip(penultimate,hands)):
        raise AssertionError("illegal penultimate action")
    target=advance(target,penultimate)
    if target>10:
        return True
    remain=[list(h) for h in hands]
    for seat,value in enumerate(penultimate):
        remain[seat].remove(value)
    if n==4:
        assert tuple(map(len,remain))==(2,2,1,1)
        return any(advance(target,last)>10 for last
                   in product(*(sorted(set(h)) for h in remain)))
    assert all(len(h)==1 for h in remain)
    return advance(target,tuple(h[0] for h in remain))>10

def witness(n):
    hands=RESIDUAL[n]
    rows=PUBLIC[n]
    assert n in (4,5,6) and all(len(row)==n for row in rows)
    assert len(rows)=={4:5,5:4,6:3}[n]
    original=tuple(tuple(h)+tuple(row[s] for row in rows)
                   for s,h in enumerate(hands))
    assert tuple(map(len,original))=={
        4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[n]
    assert Counter(v for h in original for v in h)==Counter({
        k:3 for k in range(1,11)})
    target=1
    for row in rows:
        target=advance(target,row)
    assert target==8
    assert sum(row.count(8) for row in rows)==2
    assert Counter(v for h in hands for v in h)[8]==1
    old=OLD[n]
    pull=(8,)+old[1:]
    assert old[0]==9 and old[0] in hands[0]
    assert old[1:]==pull[1:]
    assert winning_tail(n,target,hands,old) is True
    assert winning_tail(n,target,hands,pull) is False
    return dict(players=n,public_rounds=len(rows),target=target,
                prior_target_copies_spent=2,
                old_win=True,scarce_target_pull_win=False,
                old_sixth_or_penultimate=old,pull_penultimate=pull,
                original_hands_lengths=tuple(map(len,original)))

if __name__=="__main__":
    import json
    for n in (4,5,6):
        print("H422_PROVED "+json.dumps(witness(n),sort_keys=True))
