"""H555 legal original 4/5/6 opening rank-four joint mask trial.

Discovery uses only first 3000-deal block, validation is a disjoint 3000-deal
development block. No untouched championship holdouts and no full-game wins.
FOUR mask 11 is a fixed mathematical test, not training-selected. FIVE/SIX
select within rank-four marginal-information-equivalent mask families.
All opponent hands are accessed by the AFTERGAME EVALUATOR only.
"""
import argparse
import json
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

BASE={4:(1,6,0,6),5:(1,1,2,4,6),6:(1,1,2,2,4,4)}
RISK={4:5,5:3,6:7}
START={4:(20412240000,20412241000),
       5:(20412250000,20412251000),
       6:(20412260000,20412261000)}
GAMES=3000

def deal(n,seed):
    deck=[v for v in range(1,11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return tuple(tuple(deck[s::n]) for s in range(n))

def pick(hand,seat,n,mask):
    roles=BASE[n][seat] | (8 if (mask>>seat)&1 else 0)
    for v in range(1,5):
        if (roles>>(v-1))&1 and v in hand:
            return v
    high=[v for v in hand if v>=5]
    if high:
        doubled=[v for v in high if hand.count(v)>=2]
        return max(doubled if doubled else high)
    return min(hand)

def score(hands,n,mask):
    plays=tuple(pick(hand,s,n,mask) for s,hand in enumerate(hands))
    counts=Counter(plays)
    target=1
    while target<=10 and counts[target]==1:
        target+=1
    fatal=int(any(counts[v]==3 for v in range(target,11)))
    return (int(target>=4),int(target>=5),fatal,plays,target)

def family(n):
    if n==4:
        return (5,11)
    if n==5:
        return tuple(sum(1<<i for i in ids) for ids in combinations(range(4),2))
    return tuple(sum(1<<i for i in ids) for ids in combinations(range(6),3))

def exact_p(a,b):
    total=a+b
    return min(1.,2*sum(comb(total,i) for i in range(min(a,b)+1))/2**total) if total else 1.

def block(n,start,games=GAMES,masks=None):
    assert n in (4,5,6) and start in START[n] and 1<=games<=GAMES
    masks=tuple(masks if masks is not None else family(n))
    sums={m:Counter() for m in masks}
    flags={m:bytearray(games) for m in masks}
    fatal_flags={m:bytearray(games) for m in masks}
    witnesses={}
    for k in range(games):
        seed=start+k
        hands=deal(n,seed)
        assert sum(map(len,hands))==30
        assert Counter(x for h in hands for x in h)==Counter({v:3 for v in range(1,11)})
        assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
        for mask in masks:
            a,b,c,plays,target=score(hands,n,mask)
            assert len(plays)==n and all(plays[s] in h for s,h in enumerate(hands))
            sums[mask]['through3']+=a
            sums[mask]['through4']+=b
            sums[mask]['fatal']+=c
            flags[mask][k]=b
            fatal_flags[mask][k]=c
            if mask in (RISK[n],11):
                witnesses.setdefault(f'{mask}_through4_{b}_fatal_{c}',
                    {'seed':seed,'plays':plays,'target':target})
    return {'n':n,'start':start,'games':games,
            'metrics':{str(m):dict(sums[m]) for m in masks},
            'flags':flags,'fatal_flags':fatal_flags,'witnesses':witnesses}

def select(n,metrics):
    """Training-only selection, no validation access."""
    if n==4:
        return 11
    return max(family(n),
               key=lambda m:(metrics[str(m)]['through4']-2*metrics[str(m)]['fatal'],
                             metrics[str(m)]['through4'],-m))

def paired(a,b):
    rescues=sum(x and not y for x,y in zip(a,b))
    regressions=sum(y and not x for x,y in zip(a,b))
    return {'rescues':rescues,'regressions':regressions,
            'exact_two_sided_p':exact_p(rescues,regressions)}

def trial(n,games=GAMES):
    train=block(n,START[n][0],games)
    candidate=select(n,train['metrics'])
    validation=block(n,START[n][1],games,
                     (RISK[n],candidate) if candidate!=RISK[n] else (candidate,))
    return {
        'experiment':'H555','n':n,'training_start':START[n][0],
        'validation_start':START[n][1],'games_per_block':games,
        'chart_family':family(n),'risk_chart':RISK[n],
        'train_metrics':train['metrics'],
        'chosen_on_training_only':candidate,
        'validation_metrics':validation['metrics'],
        'validation_through4_paired':paired(validation['flags'][candidate],
                                           validation['flags'][RISK[n]]),
        'validation_fatal_avoided_vs_created':paired(validation['fatal_flags'][RISK[n]],
                                                    validation['fatal_flags'][candidate]),
        'validation_examples':validation['witnesses'],
        'full_30_original_physical_cards':True,'one_card_per_seat':True,
        'first_round_only':True,'no_championship_holdouts':True,
        'note':'Risk chart is NOT a full-game champion; no full-game victory evidence.'}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,choices=(4,5,6),required=True)
    p.add_argument('--games',type=int,default=GAMES)
    args=p.parse_args()
    print('H555_COMPLETE '+json.dumps(trial(args.players,args.games),sort_keys=True))
