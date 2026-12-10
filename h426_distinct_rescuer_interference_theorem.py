"""H426 exact ORIGINAL thirty-card counterexample: rescuer flips are noncomposable.

All four/five/six witnesses are reachable through legal publicly attributable,
one-card-per-seat actions. This is an OFFLINE constructive theorem, not a
playable team optimizer or an observed champion regression.
"""
from collections import Counter
from itertools import product
from game import play
from final_round_reservation import independent_replay

# First rows were chosen to reach TARGET 9 without accidentally winning.
# Residual hands at penultimate turn follow each prefix.
EXAMPLES = {
  4: (
      [[1,2,9,10], [3,4,5,10], [6,7,8,1],
       [2,3,6,7], [4,5,6,8]],
      [[9,7,4], [9,8,5], [10,2], [1,3]],
      [9,9,10,1]),
  5: (
      [[1,2,3,4,9], [5,6,7,8,10],
       [2,4,5,6,7], [4,5,6,8,10]],
      [[9,7], [9,8], [10,2], [1,1], [3,3]],
      [9,9,2,1,3]),
  6: (
      [[1,2,3,4,9,10], [5,6,7,8,10,2],
       [5,5,6,6,7,8]],
      [[9,7], [9,8], [10,2], [1,1], [3,3], [4,4]],
      [9,9,2,1,3,4]),
}

def advance(target, row):
    counts = Counter(row)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target

def exact_outcome(players, prefix, residual, first):
    """Tests EVERY valid final card, not a fortunate scripted last choice."""
    t=1
    for row in prefix:
        t=advance(t,row)
    assert t == 9
    assert len(first) == players
    state=[list(h) for h in residual]
    for hand,v in zip(state,first):
        assert v in hand
        hand.remove(v)
    t=advance(t,first)
    if t>10:return True
    return any(advance(t,last)>10
               for last in product(*(sorted(set(h)) for h in state)))

def check(players):
    prefix,residual,incumbent=EXAMPLES[players]
    rounds={4:7,5:6,6:5}[players]
    assert len(prefix)==rounds-2
    assert all(len(row)==players for row in prefix)
    original=[list(row[s] for row in prefix)+list(residual[s])
              for s in range(players)]
    assert tuple(map(len,original)) == ({4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players])
    assert Counter(v for h in original for v in h)==Counter({r:3 for r in range(1,11)})
    t=1
    for row in prefix:
        t=advance(t,row)
    assert t==9

    alone_a=list(incumbent);alone_a[0]=7
    alone_b=list(incumbent);alone_b[1]=8
    together=list(incumbent);together[0]=7;together[1]=8
    cases={"incumbent":(incumbent,False),
           "seat_0_only":(alone_a,True),
           "seat_1_only":(alone_b,True),
           "both_distinct":(together,False)}
    for label,(penult,expected) in cases.items():
        assert exact_outcome(players,prefix,residual,penult)==expected, label
        # A policy defined entirely by public round number, own hand and seat.
        # The scripted actions are legal conditional on this one exhibited deal.
        def scripted(hand,target,history,seat,rng):
            r=len(history)
            wanted=prefix[r][seat] if r<len(prefix) else (
                penult[seat] if r==len(prefix) else min(hand))
            assert wanted in hand
            return wanted
        won,history=play(original,scripted,trace=True,cards_per_turn=1)
        assert (independent_replay(original,history)>10)==won
        assert won==expected,(players,label,history)
        assert len(history)<=rounds
        assert all(tuple(s for s,_ in choices)==tuple(range(players))
                   for _before,choices,_after in history)
    assert not exact_outcome(players,prefix,residual,together)
    print("H426_EXACT_PASS",players,"rounds",rounds,
          "initial_target",9,
          "incumbent=LOSE","seat0=WIN","seat1=WIN","both=LOSE",
          "individual_substitutes_distinct",7,8,flush=True)

if __name__=="__main__":
    for n in (4,5,6):
        check(n)
