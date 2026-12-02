"""Exact fully informed reachability benchmark for a reduced Count to 10.

Three players, 3 copies of each value 1..K, each initially K cards,
2 *distinct* values per active player whenever available; duplicate-only
fallback plays one. Enumerates each balanced distribution of physical
cards with exact combinatorial weights, and solves every position by
exhaustive centralized, fully informed dynamic programming.

This is an *upper bound* for private-information strategies in the
reduced game, NOT a playable strategy or a full-game optimality result.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from math import factorial

def legal_moves(hand):
    unique=sorted(set(hand))
    if not unique:
        return ((),)
    return tuple(combinations(unique,min(2,len(unique))))

def apply(hands,target,choices,top):
    remaining=[list(h) for h in hands]
    played=Counter()
    for p,move in enumerate(choices):
        for value in move:
            remaining[p].remove(value)
            played[value]+=1
    while target<=top and played[target]==1:
        target+=1
    return tuple(tuple(sorted(h)) for h in remaining),target

@lru_cache(None)
def omniscient_win(hands,target,top):
    if target>top:
        return True
    if not any(hands):
        return False
    for choices in product(*(legal_moves(h) for h in hands)):
        next_hands,next_target=apply(hands,target,choices,top)
        if omniscient_win(next_hands,next_target,top):
            return True
    return False

def policy_decentralized(hand,target,history,player,top,certified=True):
    values=sorted(set(hand))
    owner=lambda v: (v-1+len(history))%3==player
    order=([v for v in values if v>=target and owner(v)] +
           [v for v in values if v<target and owner(v)] +
           [v for v in values if v<target and not owner(v)] +
           [v for v in values if v>=target and not owner(v)])
    if certified:
        local=Counter(hand)
        discarded=Counter(v for _,reveal,_ in history for _,v in reveal)
        cert=[v for v in range(target,top+1) if local[v]>0 and local[v]+discarded[v]==3]
        lead=[target] if target in hand and owner(target) else []
        order=list(dict.fromkeys(lead+cert+order))
    else:
        if target in hand and sum(v==target for _,reveal,_ in history for _,v in reveal)==2:
            order=[target]+[v for v in order if v!=target]
    return tuple(order[:min(2,len(order))])

def run_private(hands,top,certified=True):
    target=1
    history=[]
    hands=[list(h) for h in hands]
    while any(hands) and target<=top:
        moves=tuple(policy_decentralized(h,target,tuple(history),p,top,certified) for p,h in enumerate(hands))
        before=target
        played=Counter()
        reveal=[]
        for p,move in enumerate(moves):
            for v in move:
                hands[p].remove(v)
                played[v]+=1
                reveal.append((p,v))
        while target<=top and played[target]==1:
            target+=1
        history.append((before,tuple(reveal),target))
    return target>top

def hand_partitions(top):
    """All balanced 3-way allocations, with exact physical-deck weights."""
    allocations=[(a,b,3-a-b) for a in range(4) for b in range(4-a)]
    for columns in product(allocations,repeat=top):
        if all(sum(col[p] for col in columns)==top for p in range(3)):
            hands=tuple(tuple(v for v,col in enumerate(columns,1) for _ in range(col[p])) for p in range(3))
            weight=1
            for col in columns:
                weight*=factorial(3)//(factorial(col[0])*factorial(col[1])*factorial(col[2]))
            yield hands,weight

def main(top=3):
    total=oracle=private=old=0
    impossible=[]
    missed=[]
    allocations=0
    for hands,weight in hand_partitions(top):
        allocations+=1
        total+=weight
        perfect=omniscient_win(hands,1,top)
        now=run_private(hands,top,True)
        previous=run_private(hands,top,False)
        oracle+=weight*perfect
        private+=weight*now
        old+=weight*previous
        if not perfect and len(impossible)<3: impossible.append(hands)
        if perfect and not now and len(missed)<3: missed.append(hands)
    expected=factorial(3*top)//factorial(top)**3
    assert total==expected,(total,expected)
    assert private<=oracle and old<=oracle
    print(f'target 1..{top}; 3 copies each; 3 players with {top} initial cards; 2 distinct per round')
    print(f'{allocations} distinct allocation tables; total labeled-card deals {total}')
    print(f'fully informed best possible {oracle}/{total} = {oracle/total:.8f}')
    print(f'private certificate heuristic {private}/{total} = {private/total:.8f}')
    print(f'previous rotating ownership {old}/{total} = {old/total:.8f}')
    print('example omnisciently impossible',impossible)
    print('example oracle wins where certified loses',missed)
    print(f'cached subproblems {omniscient_win.cache_info()}')
    return oracle,private,old,total

if __name__=='__main__':
    import sys
    main(int(sys.argv[1]) if len(sys.argv)>1 else 3)
