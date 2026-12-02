"""Independent mechanism and forced-one fallback audit.

10,000 different seeded deals, not used for parameter selection.
Run: python certified_diagnostics.py
"""
from random import Random
from collections import Counter
from game import deal,play,two_time_division_singleton
from certified_policy import two_certified_four,certified_values

N=10000
SEED=23300000


def audit(n=N,seed=SEED):
    table=Counter()
    counts=Counter()
    for k in range(n):
        hands=deal(3, Random(seed+k))
        records=[]
        forced=[False]
        def wrapped(hand,target,history,player,rng):
            if len(hand)>1 and len(set(hand))==1:
                forced[0]=True
            selected=two_certified_four(hand,target,history,player,rng)
            cert=set(certified_values(hand,target,history))
            records.append((len(history),target,selected,cert))
            return selected
        won,hist=play(hands,wrapped,trace=True,cards_per_turn=2)
        old=play(hands,two_time_division_singleton,cards_per_turn=2)
        table[('new_won',won)]+=1
        table[('old_won',old)]+=1
        table[('forced',forced[0],'new_won',won)]+=1
        table[('forced',forced[0],'old_won',old)]+=1
        for round_number,target,selected,cert in records:
            r_before,r_moves,r_after=hist[round_number]
            for value in selected:
                if value in cert:
                    counts['certified_played']+=1
                    if value>target: counts['ahead_certified_played']+=1
                    if r_before<=value<r_after: counts['certified_counted']+=1
                    else: counts['certified_not_counted']+=1
    print('seeds',seed,seed+n-1,'deals',n)
    print('overall wins',table[('new_won',True)],'old',table[('old_won',True)])
    for forced in (False,True):
        print('forced fallback',forced,'n',
              sum(table[('forced',forced,'new_won',w)] for w in (True,False)),
              'new wins',table[('forced',forced,'new_won',True)],
              'old wins on same subset',table[('forced',forced,'old_won',True)])
    print('certificate counts',dict(counts))

if __name__=='__main__': audit()
