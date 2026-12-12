"""H582 adversarial discovery search; frozen seed and neighborhood.
Run python h582_adversarial_search.py to reexplore 120,000 proposed swaps.
Only the deterministic archived H582 witness is needed for the theorem.
"""
import argparse
from random import Random
from game import deal
from h582_rank_invisibility import eligible_pairs,colorful_matching
H581_START=(
 (3,3,9,9,9,10),(2,2,2,4,4,10),(3,4,5,5,5,6),
 (1,1,1,8,8,8),(6,6,7,7,7,10))

def score(hands):
    options=tuple(eligible_pairs(h) for h in hands)
    if any(not o for o in options):return (-1000,)*4
    if colorful_matching(options) is not None:return (-100,)*4
    lengths=sorted(map(len,options))
    return lengths[0],sum(lengths),lengths[1],lengths[-1]

def reward(sc):
    if sc[0]>=0:return sc[0]*100+sc[1]*3
    return 5 if sc[0]==-100 else -500

def search(steps=120000,restarts=20,seed=582002):
    rng=Random(seed)
    best=None
    visited=0
    for restart in range(restarts):
        hands=[list(h) for h in deal(5,Random(rng.randrange(10**12)))]
        if restart%2==0:hands=[list(h) for h in H581_START]
        old=score(hands)
        for i in range(steps//restarts):
            a,b=rng.sample(range(5),2)
            x,y=rng.randrange(6),rng.randrange(6)
            hands[a][x],hands[b][y]=hands[b][y],hands[a][x]
            new=score(hands)
            temperature=0.004+0.03*max(0,(steps//restarts-i)/(steps//restarts))
            if reward(new)>=reward(old) or rng.random()<temperature:
                old=new
            else:
                hands[a][x],hands[b][y]=hands[b][y],hands[a][x]
            if old[0]>=0:
                visited+=1
                if best is None or old>best[0]:
                    best=(old,tuple(tuple(sorted(h)) for h in hands),i,restart)
    return {'best':best,'obstructed_steps':visited,
            'steps':steps,'restarts':restarts,'seed':seed}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--steps',type=int,default=120000)
    p.add_argument('--restarts',type=int,default=20)
    p.add_argument('--seed',type=int,default=582002)
    a=p.parse_args()
    print(search(a.steps,a.restarts,a.seed))
