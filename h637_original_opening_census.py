"""H637 deterministic original 30-card paired 4/5/6 first-row experiment; opening only."""
import argparse,json
from collections import Counter
from math import comb
from random import Random
from h637_original_slot_weights import SIZES
from h637_tiered_filler_information import first_action
COHORTS=(20643000000,20643100000)
GAMES=12000
def cohort(n,start,games=GAMES):
    assert n in SIZES and start in COHORTS and games>=2
    names=('low','high','alternating')
    stats={m:Counter() for m in names}
    observed={m:{k:bytearray() for k in ('through3','through4','extinct')} for m in names}
    for j in range(games):
        deck=[v for v in range(1,11) for _ in range(3)]
        Random(start+n*100000+j).shuffle(deck)
        hands=[deck[s::n] for s in range(n)]
        assert tuple(map(len,hands))==SIZES[n]
        for name in names:
            actions=[]
            for seat,hand in enumerate(hands):
                c=tuple(hand.count(r) for r in range(1,11))
                action=first_action(c,seat,n,name)
                assert action in hand
                actions.append(action)
            f=Counter(actions)
            target=1
            while f[target]==1:target+=1
            outcomes={'through3':target>=4,'through4':target>=5,
                      'extinct':any(f[r]==3 for r in range(4,11))}
            for metric,value in outcomes.items():
                observed[name][metric].append(int(value))
                stats[name][metric]+=int(value)
    assert len({stats[x]['through3'] for x in names})==1
    pairs={}
    for a,b in (('alternating','low'),('alternating','high')):
        pairs[a+'_vs_'+b]={}
        for k in ('through3','through4','extinct'):
            x,y=observed[a][k],observed[b][k]
            aa=sum(u and not v for u,v in zip(x,y))
            bb=sum(v and not u for u,v in zip(x,y))
            m=aa+bb
            p=min(1.,2*sum(comb(m,t) for t in range(min(aa,bb)+1))/2**m) if m else 1.
            pairs[a+'_vs_'+b][k]={'a_only':aa,'b_only':bb,'p':p}
    return {'players':n,'start':start,'games':games,
            'stats':{m:dict(v) for m,v in stats.items()},'pairs':pairs,
            'flags_hex':{m:{k:bytes(v).hex() for k,v in observed[m].items()} for m in names},
            'scope':'Original first rows only, not complete-game wins'}
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,choices=(4,5,6))
    p.add_argument('--start',type=int,choices=COHORTS)
    p.add_argument('--games',type=int,default=GAMES)
    a=p.parse_args()
    for n in ((a.players,) if a.players else (4,5,6)):
        for seed in ((a.start,) if a.start else COHORTS):
            print('H637_COHORT '+json.dumps(cohort(n,seed,a.games),sort_keys=True),flush=True)
