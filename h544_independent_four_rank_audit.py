"""H544: independently reconstruct and tamper-audit H543 original physical openings.

Does not import H543 policies, metrics, sampler, or simulator. Uses the genuine
30-card physical deck, independently shuffled; championship control is called
only with the current acting player's hand and a null public history.
"""
import argparse
import json
from collections import Counter
from math import comb
from pathlib import Path
from random import Random
from standard_champions import champion_standard

PATH=Path(__file__).with_name('H544_CAPTURED_H543_ORIGINAL_OPENINGS.json')
ROLES={4:(1,6,0,6),5:(1,1,2,4,6),6:(1,1,2,2,4,4)}
BITMASKS={4:(5,5),5:(31,3),6:(15,7)}
STARTS={4:(20412040000,20412041000),
        5:(20412050000,20412051000),
        6:(20412060000,20412061000)}
NAMES=('champion','best_four','low_extinction')
LITERAL_METRICS=('through3','through4','fatal_needed')

def physical(n,seed):
    pack=[number for number in range(1,11) for copy in range(3)]
    Random(seed).shuffle(pack)
    return tuple(tuple(pack[i::n]) for i in range(n))

def own_choice(hand,n,seat,kind):
    opt=BITMASKS[n][0 if kind=='best_four' else 1]
    eligible=ROLES[n][seat]
    if opt & (1<<seat):eligible|=8
    for number in (1,2,3,4):
        if eligible & (1<<(number-1)) and number in hand:
            return number
    remaining=Counter(number for number in hand if number>4)
    if remaining:
        duplicates=[v for v,c in remaining.items() if c>1]
        return max(duplicates if duplicates else remaining)
    return min(hand)

def observation(n,seed,kind):
    hands=physical(n,seed)
    assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
    assert Counter(v for h in hands for v in h)==Counter({r:3 for r in range(1,11)})
    rng=Random(seed+10000000)
    champion=champion_standard(n) if kind=='champion' else None
    picks=[]
    for seat,hand in enumerate(hands):
        card=(champion(hand,1,(),seat,rng) if champion
              else own_choice(hand,n,seat,kind))
        assert card in hand
        picks.append(card)
    shown=Counter(picks);target=1
    while target<=10 and shown[target]==1:target+=1
    result={
      'through3':int(target>3),
      'through4':int(target>4),
      'fatal_needed':int(any(shown[r]==3 for r in range(target,11))),
      'low_four_extinctions':sum(shown[r]==3 for r in range(1,5)),
      'any_future_triples':sum(shown[r]==3 for r in range(target,11))}
    return result

def exact_p(a,b):
    if a+b==0:return 1.
    return min(1.,2*sum(comb(a+b,i) for i in range(min(a,b)+1))/2**(a+b))

def verify(payload,n,start,limit=None):
    assert n in STARTS and start in STARTS[n]
    assert payload['experiment']=='H543'
    assert payload['n']==n and payload['start']==start
    assert payload['games']==300 and payload['original_decks']
    assert payload['one_card_per_seat'] and payload['opening_only']
    assert payload['exact_role_charts']=={'best':BITMASKS[n][0],'risk':BITMASKS[n][1]}
    if limit is None:limit=payload['games']
    assert 1<=limit<=payload['games']
    arrays={}
    for kind in NAMES:
        arrays[kind]={}
        for metric in LITERAL_METRICS:
            bits=bytes.fromhex(payload['flags_hex'][kind][metric])
            assert len(bits)==payload['games']
            assert all(bit in (0,1) for bit in bits)
            arrays[kind][metric]=bits
        reconstructed=Counter()
        for k in range(payload['games']):
            values=observation(n,start+k,kind)
            if k<limit:
                for metric in LITERAL_METRICS:
                    assert values[metric]==arrays[kind][metric][k],(
                        'H544 ORIGINAL PHYSICAL MISMATCH',n,start,k,kind,metric)
            for key,value in values.items():reconstructed[key]+=value
        assert dict(reconstructed)==payload['metrics'][kind]
    for kind in NAMES[1:]:
        a=arrays[kind]['through4'];b=arrays['champion']['through4']
        rescues=sum(bool(x and not y) for x,y in zip(a,b))
        regressions=sum(bool(y and not x) for x,y in zip(a,b))
        paired=payload['paired_through4'][kind]
        assert (rescues,regressions)==(paired['rescues'],paired['regressions'])
        assert abs(exact_p(rescues,regressions)-paired['p'])<1e-13
    return {'n':n,'start':start,'games':payload['games'],
            'literal_bits_verified':len(NAMES)*len(LITERAL_METRICS)*payload['games'],
            'all_metrics_verified':True,'paired_matched_verified':True}

def archive():
    data=json.loads(PATH.read_text())
    assert data['experiment']=='H543'
    assert data['source_run_id']==48897697565
    assert len(data['source_job_ids'])==6
    assert len(set(data['source_job_ids']))==6
    assert len(data['original_cohorts'])==6
    seen={(o['n'],o['start']) for o in data['original_cohorts']}
    assert seen=={(n,start) for n,starts in STARTS.items() for start in starts}
    return data

def audit(n,start):
    data=archive()
    original=next(p for p in data['original_cohorts']
                  if p['n']==n and p['start']==start)
    result=verify(original,n,start)
    print('H544_COMPLETE '+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,required=True)
    p.add_argument('--start',type=int,required=True)
    args=p.parse_args();audit(args.players,args.start)
