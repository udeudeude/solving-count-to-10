"""Exploratory search of fixed numerical ownership penalties (negative result).

Independent from time-rotating search. Uses training/validation disjoint seeds.
"""
from random import Random
from game import deal, play, two_lowest, two_modulo


def soft_role(hand, target, history, player, rng,
              penalty=3, obsolete='last', radius=0, blocks=False):
    def owner(v):
        return ((v-1)//3)%3 if blocks else (v-1)%3
    def priority(v):
        owned = owner(v) == player
        if v >= target:
            return (v-target) + (0 if owned else penalty) + (radius if v > target+1 else 0)
        if obsolete == 'first':
            return (v-target) + (0 if owned else penalty)
        if obsolete == 'middle':
            return penalty+1 + (0 if owned else penalty) + (target-v)*0.01
        if obsolete == 'last':
            return 100 + (target-v)*0.01 + (0 if owned else penalty)
        return penalty/2 if owned else 50
    ordered = sorted(set(hand), key=lambda v:(priority(v),v))
    return tuple(ordered[:min(2,len(ordered))])


def wrap(name, **params):
    def policy(hand, target, history, player, rng):
        return soft_role(hand,target,history,player,rng,**params)
    policy.__name__ = name
    return policy


def evaluate(policies, n, seed):
    wins=[0]*len(policies)
    for k in range(n):
        hands=deal(3,Random(seed+k))
        for i,policy in enumerate(policies):
            wins[i]+=play(hands,policy,cards_per_turn=2)
    return [(p.__name__,v,n) for p,v in zip(policies,wins)]


def run():
    candidates=[two_lowest,two_modulo]
    for blocks in (False,True):
        for obsolete in ('first','middle','last','special'):
            for penalty in (0,1,2,3,5,8,15):
                for radius in (0,2):
                    name=f'role_block{int(blocks)}_{obsolete}_p{penalty}_r{radius}'
                    candidates.append(wrap(name,penalty=penalty,obsolete=obsolete,
                                           radius=radius,blocks=blocks))
    training=sorted(evaluate(candidates,300,20261202),key=lambda r:r[1],reverse=True)
    print('Train 300 deals seeds 20261202..20261501:')
    print(*training[:15],sep='\n')
    top={name for name,_,_ in training[:7]}
    finalists=[p for p in candidates if p.__name__ in top or p in candidates[:2]]
    print('Exploratory validation 3000 deals seeds 20300000..20302999:')
    print(*sorted(evaluate(finalists,3000,20300000),key=lambda r:r[1],reverse=True),sep='\n')


if __name__ == '__main__':
    run()
