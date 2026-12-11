"""H543: prospectively frozen FOUR/FIVE/SIX original-deck first-row comparisons.

Only first-round progress is assessed. No complete-game winning claims.
Every live action uses own hand, public state, acting seat, and seeded RNG.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random
from game import deal
from standard_champions import champion_standard

BASE={4:(1,6,0,6),5:(1,1,2,4,6),6:(1,1,2,2,4,4)}
BEST={4:5,5:31,6:15}
RISK={4:5,5:3,6:7}
STARTS={4:(20412040000,20412041000),
        5:(20412050000,20412051000),
        6:(20412060000,20412061000)}
MODES=('champion','best_four','low_extinction')
METRICS=('through3','through4','fatal_needed','low_four_extinctions',
         'any_future_triples')

def role_pick(hand,seat,n,mask):
    if n not in BASE or not 0<=seat<n or not hand:
        raise ValueError('invalid one-card original STANDARD action')
    roles=BASE[n][seat] | (8 if mask & (1<<seat) else 0)
    for rank in range(1,5):
        if roles & (1<<(rank-1)) and rank in hand:
            return rank
    high=[rank for rank in hand if rank>=5]
    if high:
        doubled=[rank for rank in high if hand.count(rank)>=2]
        return max(doubled if doubled else high)
    return min(hand)

def first_row(original,n,mode,seed):
    if mode not in MODES:raise ValueError('unknown frozen arm')
    mask=BEST[n] if mode=='best_four' else RISK[n]
    champion=champion_standard(n) if mode=='champion' else None
    rng=Random(seed+10000000)
    moves=[]
    for seat,hand in enumerate(original):
        pick=(champion(tuple(hand),1,(),seat,rng) if champion
              else role_pick(tuple(hand),seat,n,mask))
        assert isinstance(pick,int) and pick in hand
        moves.append((seat,pick))
    counts=Counter(rank for _,rank in moves)
    target=1
    while target<=10 and counts[target]==1:target+=1
    metrics={'through3':int(target>=4),'through4':int(target>=5),
      'fatal_needed':int(any(counts[r]==3 for r in range(target,11))),
      'low_four_extinctions':sum(counts[r]==3 for r in range(1,5)),
      'any_future_triples':sum(counts[r]==3 for r in range(target,11))}
    return tuple(moves),metrics,target

def exact_p(rescues,regressions):
    n=rescues+regressions
    if not n:return 1.0
    return min(1.,2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))/2**n)

def trial(n,start,games=300):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=300:
        raise ValueError('H543 frozen first-round development cohorts only')
    sizes=(8,8,7,7) if n==4 else (30//n,)*n
    flags={m:{k:bytearray(games) for k in METRICS[:3]} for m in MODES}
    sums={m:Counter() for m in MODES};witnesses={}
    for i in range(games):
        seed=start+i;original=deal(n,Random(seed))
        assert tuple(map(len,original))==sizes
        assert Counter(v for h in original for v in h)==Counter({r:3 for r in range(1,11)})
        rows={}
        for mode in MODES:
            moves,metrics,target=first_row(original,n,mode,seed)
            assert len(moves)==n and tuple(seat for seat,_ in moves)==tuple(range(n))
            assert all(rank in original[seat] for seat,rank in moves)
            assert 1<=target<=11
            for k,v in metrics.items():sums[mode][k]+=v
            for k in flags[mode]:flags[mode][k][i]=metrics[k]
            rows[mode]=(moves,metrics,target)
        for mode in MODES[1:]:
            if rows[mode][1]['through4'] != rows['champion'][1]['through4']:
                tag=mode+('_rescue' if rows[mode][1]['through4'] else '_regression')
                witnesses.setdefault(tag,{'seed':seed,'champion':rows['champion'][0],
                    'candidate':rows[mode][0],'champion_target':rows['champion'][2],
                    'candidate_target':rows[mode][2]})
    paired={}
    for mode in MODES[1:]:
        rescues=sum(a and not b for a,b in zip(flags[mode]['through4'],flags['champion']['through4']))
        losses=sum(b and not a for a,b in zip(flags[mode]['through4'],flags['champion']['through4']))
        paired[mode]=dict(rescues=rescues,regressions=losses,p=exact_p(rescues,losses))
    result=dict(experiment='H543',n=n,start=start,games=games,
      original_decks=True,one_card_per_seat=True,opening_only=True,
      exact_role_charts={'best':BEST[n],'risk':RISK[n]},
      metrics={m:dict(sums[m]) for m in MODES},
      flags_hex={m:{k:bytes(v).hex() for k,v in d.items()} for m,d in flags.items()},
      paired_through4=paired,witnesses=witnesses,
      caution='Opening progress is not full-game success; no champion promotion or holdout exposure.')
    print('H543_COMPLETE '+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,required=True)
    p.add_argument('--start',type=int,required=True)
    p.add_argument('--games',type=int,default=300)
    a=p.parse_args();trial(a.players,a.start,a.games)
