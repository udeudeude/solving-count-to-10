"""Training: guard endangered privately certified future values.
Only local hand, target, public history, and player identity are observed.
"""
from collections import Counter
from random import Random
from game import deal,play,two_time_division_order
from certified_policy import two_certified_four

def guard(min_copies=1, near_exception=4, when_burn=False, target_owner=True, spare_order='ascending'):
    def policy(hand,target,history,player,rng):
        order=two_time_division_order(hand,target,history,player)
        local=Counter(hand)
        public=Counter(v for _,moves,_ in history for _,v in moves)
        lead=[target] if target_owner and target in local and (target-1+len(history))%3==player else []
        cert=[]
        for v in range(target,min(11,target+4)):
            if local[v]==0 or local[v]+public[v]!=3: continue
            gap=v-target
            if gap>0 and local[v]<min_copies and gap>=near_exception: continue
            cert.append(v)
        if spare_order=='spares-first':
            cert.sort(key=lambda v:(local[v]==1,v))
        elif spare_order=='singletons-first':
            cert.sort(key=lambda v:(local[v]!=1,v))
        elif spare_order=='descending':
            cert.reverse()
        if when_burn and len(cert)>1 and target in cert:
            cert=[target]+[v for v in cert if v!=target]
        priority=list(dict.fromkeys(lead+cert+order))
        return tuple(priority[:min(2,len(priority))])
    policy.__name__=f'guard_c{min_copies}_near{near_exception}_owner{int(target_owner)}_{spare_order}'
    return policy

def training(policies,n,seed):
    wins=[0]*len(policies)
    for k in range(n):
        hands=deal(3,Random(seed+k))
        for j,p in enumerate(policies):
            wins[j]+=play(hands,p,cards_per_turn=2)
    return sorted(zip(wins,[p.__name__ for p in policies]),reverse=True)

if __name__=='__main__':
    policies=[two_certified_four]+[guard(c,near,spare_order=order) for c in (1,2,3) for near in (1,2,3,4) for order in ('ascending','spares-first','singletons-first','descending')]
    print('TRAIN initial, n=2000 seeds 23400000..23401999',flush=True)
    ranking=training(policies,2000,23400000)
    print(*ranking[:20],sep='\n',flush=True)
    finalists=[next(p for p in policies if p.__name__==name) for _,name in ranking[:10]]
    if two_certified_four not in finalists: finalists.append(two_certified_four)
    print('TRAIN followup n=6000 seeds 23410000..23415999',flush=True)
    print(*training(finalists,6000,23410000),sep='\n',flush=True)
