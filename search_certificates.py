"""Training search over privately certified numerical monopolies.

Exploratory seed ranges: 23010000..23010349 and 23020000..23022999.
None overlap either independent evaluation cohort in certified_results.py.
"""
from collections import Counter
from random import Random
from game import deal,play,two_time_division_order,two_time_division_singleton


def make_cert(horizon=3,direction='up',after='front'):
    def policy(hand,target,history,player,rng):
        order=two_time_division_order(hand,target,history,player)
        me=Counter(hand)
        played=Counter(v for _,moves,_ in history for _,v in moves)
        hi=10 if horizon==0 else min(10,target+horizon-1)
        cert=[v for v in range(target,hi+1) if me[v]>0 and me[v]+played[v]==3]
        if direction=='down': cert.reverse()
        if direction=='next': cert.sort(key=lambda v:(abs(v-(target+1)),v))
        if after=='owned_target':
            lead=[target] if target in hand and (target-1+len(history))%3==player else []
        elif after=='owned':
            lead=[v for v in order if v>=target and (v-1+len(history))%3==player]
        elif after=='target':
            lead=[target] if target in hand else []
        else: lead=[]
        order=list(dict.fromkeys(lead+cert+order))
        return tuple(order[:min(2,len(order))])
    policy.__name__=f'cert_h{horizon}_{direction}_{after}'
    return policy


def evaluate(policies,n,seed):
    wins=[0]*len(policies)
    for k in range(n):
        hands=deal(3,Random(seed+k))
        for i,p in enumerate(policies): wins[i]+=play(hands,p,cards_per_turn=2)
    return sorted([(p.__name__,v,n) for p,v in zip(policies,wins)],key=lambda x:x[1],reverse=True)


if __name__=='__main__':
    ps=[two_time_division_singleton]+[make_cert(h,d,a) for h in (1,2,3,4,5,6,8,10,0) for d in ('up','down','next') for a in ('front','owned_target','owned','target')]
    first=evaluate(ps,350,23010000)
    print('TRAIN 350 deals 23010000..23010349')
    print(*first[:18],sep='\n')
    names={x[0] for x in first[:12]}
    chosen=[p for p in ps if p.__name__ in names or p is two_time_division_singleton]
    print('TRAIN 3000 deals 23020000..23022999')
    print(*evaluate(chosen,3000,23020000),sep='\n')
