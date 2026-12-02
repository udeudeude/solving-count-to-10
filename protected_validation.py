"""Independent paired test of the last-copy protection hypothesis.

Candidates frozen from the training search; these seeds are disjoint
from training and all previous held-out cohorts.
"""
from collections import Counter
from math import sqrt
from random import Random
from game import deal,play
from certified_policy import two_certified_four
from search_protected import guard

SEED=23500000
N=20000
Z=1.95996398454

def run(n=N,seed=SEED):
    policies=(two_certified_four,guard(2,1),guard(2,2),guard(3,3))
    names=[p.__name__ for p in policies]
    wins=Counter()
    paired={name: Counter() for name in names[1:]}
    for i in range(n):
        hands=deal(3,Random(seed+i))
        outcomes=[int(play(hands,policy,cards_per_turn=2)) for policy in policies]
        for name,outcome in zip(names,outcomes):
            wins[name]+=outcome
        for name,outcome in zip(names[1:],outcomes[1:]):
            paired[name][(outcomes[0],outcome)]+=1
    print('Paired holdout',seed,seed+n-1,'n',n)
    for name in names:
        p=wins[name]/n
        d=1+Z*Z/n
        center=(p+Z*Z/(2*n))/d
        half=Z*sqrt(p*(1-p)/n+Z*Z/(4*n*n))/d
        print(name,wins[name],f'{100*p:.3f}%',f'Wilson95 {100*(center-half):.3f}..{100*(center+half):.3f}%')
        if name in paired:
            gain=paired[name][(0,1)]
            lost=paired[name][(1,0)]
            delta=(gain-lost)/n
            sem=sqrt(((gain+lost)/n-delta**2)/n)
            print('  vs champion: rescued',gain,'regressed',lost,
                  f'difference {100*delta:+.3f} +/- {100*Z*sem:.3f} percentage points (paired 95% approx)')
    return wins,paired

if __name__=='__main__': run()
