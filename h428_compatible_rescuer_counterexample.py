"""H428 constructive counterexample to universal rescuer interference.

FIVE/SIX original-deck standard games in which either of two individual
penultimate changes wins AND applying both distinct changes also wins.
The witness is mathematical/offline, not a live private-hand strategy.
"""
from collections import Counter
from itertools import product
from game import play
from final_round_reservation import independent_replay

CASES = {
  5: (
      [[9,9,1,2,3],[4,5,6,7,8],[1,2,6,7,10],[1,7,8,8,10]],
      [[2,5],[3,6],[9,4],[10,5],[4,3]],
      [2,3,4,10,4]),
  6: (
      [[9,9,1,2,3,4],[5,6,7,8,10,10],[1,2,6,7,8,8]],
      [[2,5],[3,6],[9,4],[10,5],[4,3],[1,7]],
      [2,3,4,10,4,1]),
}

def advance(target,row):
    c=Counter(row)
    while target<=10 and c[target]==1:target+=1
    return target

def evaluate(prefix,hands,first):
    t=1
    for row in prefix:t=advance(t,row)
    assert t==9
    rest=[list(h) for h in hands]
    for h,a in zip(rest,first):
        assert a in h;h.remove(a)
    t=advance(t,first)
    if t>10:return True
    return any(advance(t,last)>10 for last in
               product(*(sorted(set(h)) for h in rest)))

def check(players):
    prefix,rest,old=CASES[players]
    original=[[row[s] for row in prefix]+list(rest[s])
              for s in range(players)]
    assert Counter(v for h in original for v in h)==Counter({r:3 for r in range(1,11)})
    assert tuple(map(len,original))==((6,)*5 if players==5 else (5,)*6)
    assert len(prefix)==({5:4,6:3}[players])
    a=list(old);a[2]=9
    b=list(old);b[3]=5
    both=list(old);both[2]=9;both[3]=5
    for label,first,want in (("old",old,False),("seat2",a,True),
                             ("seat3",b,True),("both",both,True)):
        assert evaluate(prefix,rest,first)==want,(players,label)
        def scripted(hand,target,history,seat,rng):
            k=len(history)
            choice=(prefix[k][seat] if k<len(prefix) else
                    first[seat] if k==len(prefix) else min(hand))
            assert choice in hand
            return choice
        won,history=play(original,scripted,trace=True,cards_per_turn=1)
        assert (independent_replay(original,history)>10)==won
        assert won==want,(players,label)
        assert all(tuple(s for s,v in row)==tuple(range(players))
                   for _t,row,_a in history)
        assert len(history)<=({5:6,6:5}[players])
    print("H428_EXACT_PASS",players,"old_LOSE",
          "seat2_WIN","seat3_WIN","both_WIN","distinct_cards",9,5,flush=True)

if __name__=="__main__":
    for n in (5,6):check(n)
