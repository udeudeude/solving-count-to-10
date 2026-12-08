"""H292: two-rank first-turn PRIVATE count codebooks for FOUR/FIVE/SIX STANDARD.

EXACT original 30-card rank1/rank2 occupancy posterior, marginalized over
higher ranks. Finite coordinate ascent with frozen random starts finds LOCAL
optima only. All physical choices use OWN hand and public attributed history.
Full-game champion comparisons are prospective evidence, never inferred
from the local two-rank objective.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb
from random import Random

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
DEN=comb(30,3)*comb(27,3)
STARTS={4:(2036920100,2036921100),5:(2037920100,2037921100),
        6:(2038920100,2038921100)}
GAMES=300
RESTARTS=40
SEARCH_SEED=292

def compositions(total,seats):
    if seats==1:
        yield (total,)
    else:
        for first in range(total+1):
            for rest in compositions(total-first,seats-1):
                yield (first,)+rest

@lru_cache(maxsize=3)
def worlds(players):
    """Integer hypergeometric mass for each joint 1/2 seat-count profile."""
    caps=SIZES[players]
    rows=[]
    for ones in compositions(3,players):
        if any(a>s for a,s in zip(ones,caps)):continue
        for twos in compositions(3,players):
            if any(a+b>s for a,b,s in zip(ones,twos,caps)):continue
            weight=1
            for a,b,s in zip(ones,twos,caps):
                weight*=comb(s,a)*comb(s-a,b)
            rows.append((tuple(zip(ones,twos)),weight))
    assert sum(weight for _,weight in rows)==DEN
    return tuple(rows)

def choices(pair,cap):
    a,b=pair
    if a+b>cap:return ()
    result=[]
    if a+b<cap:result.append(0)
    if a:result.append(1)
    if b:result.append(2)
    return tuple(result)

def default_table(players):
    """Conservative initialization, not a theorem or a prior champion."""
    result=[]
    for seat,cap in enumerate(SIZES[players]):
        table={}
        for a,b in product(range(4),repeat=2):
            opts=choices((a,b),cap)
            if not opts:continue
            if (a>=2 or (a==1 and seat==0)) and 1 in opts:v=1
            elif (b>=2 or (b==1 and seat==1)) and 2 in opts:v=2
            elif 0 in opts:v=0
            else:v=opts[-1]
            table[(a,b)]=v
        result.append(table)
    return result

def score(players,tables):
    both=one_only=two_only=0
    for counts,weight in worlds(players):
        moves=[tables[s][counts[s]] for s in range(players)]
        one=moves.count(1)==1
        two=moves.count(2)==1
        both+=weight*one*two
        one_only+=weight*one
        two_only+=weight*two
    return both,one_only,two_only

@lru_cache(maxsize=3)
def optimize(players):
    """Forty seeded coordinate-ascent starts; no assertion of global optimum."""
    caps=SIZES[players];rng=Random(SEARCH_SEED+players)
    ws=worlds(players)
    best=-1;best_tables=None
    objectives=[]
    for start in range(RESTARTS):
        tables=default_table(players) if start==0 else [
            {pair:rng.choice(choices(pair,cap))
             for pair in product(range(4),repeat=2) if choices(pair,cap)}
            for cap in caps]
        for sweep in range(30):
            changes=0
            order=range(players) if start%2==0 else range(players-1,-1,-1)
            for seat in order:
                benefit={pair:{a:0 for a in choices(pair,caps[seat])}
                         for pair in tables[seat]}
                for counts,weight in ws:
                    n1=n2=0
                    for s in range(players):
                        if s==seat:continue
                        a=tables[s][counts[s]]
                        n1+=a==1
                        n2+=a==2
                    for a in benefit[counts[seat]]:
                        if n1+(a==1)==1 and n2+(a==2)==1:
                            benefit[counts[seat]][a]+=weight
                for pair,value in benefit.items():
                    previous=tables[seat][pair]
                    optimum=max(value.values())
                    if value[previous]<optimum:
                        tables[seat][pair]=min(a for a,v in value.items()
                                              if v==optimum)
                        changes+=1
            if not changes:break
        got=score(players,tables)[0]
        objectives.append(got)
        if got>best:
            best=got
            best_tables=tuple(dict(t) for t in tables)
    assert best_tables is not None
    return best_tables,{'players':players,'denominator':DEN,'both_count':best,
                        'both_probability':best/DEN,
                        'baseline':score(players,default_table(players)),
                        'all_local_objectives':objectives,
                        'best_scores':score(players,best_tables)}

def exact_best_response_audit(players):
    """Verify every private type is a best reply; not a global-optimality proof."""
    tables,_=optimize(players)
    current=score(players,tables)[0]
    n=0
    for s,cap in enumerate(SIZES[players]):
        for pair in tables[s]:
            old=tables[s][pair]
            for choice in choices(pair,cap):
                if choice==old:continue
                copy=[dict(t) for t in tables]
                copy[s][pair]=choice
                assert score(players,copy)[0]<=current
                n+=1
    return n

class H292DualOpening:
    """Legal private one-card rule; intentionally NON-BAYESIAN continuation.

    H196/H216/H262 Bayesian posteriors cannot be reused after changing the
    opening. Later turns instead delegate to H186's non-posterior safe cutoff.
    """
    def __init__(self,players):
        from h186_count_certificate_standard import CountCertificateCharter
        self.players=players
        self.tables=optimize(players)[0]
        self.fallback=CountCertificateCharter(players,'count_first_certificate')

    def __call__(self,hand,target,history,seat,rng):
        if history:return self.fallback(hand,target,history,seat,rng)
        if target!=1:raise AssertionError('H292 starts at rank 1')
        a=hand.count(1);b=hand.count(2)
        code=self.tables[seat][(a,b)]
        if code:
            if code not in hand:raise AssertionError('private code missing card')
            return code
        # Marginalized symbol 0 means a physical card >2. Prefer a normal
        # opening fallback if it is legal; otherwise expend lowest >2.
        suggested=self.fallback(hand,target,history,seat,rng)
        if suggested>2:return suggested
        residual=[v for v in hand if v>2]
        if not residual:raise AssertionError('unphysical zero symbol')
        return min(residual)

def paired_p(rescues,regressions):
    n=rescues+regressions
    if not n:return 1.0
    return min(1.0,2*sum(comb(n,k) for k in
                         range(min(rescues,regressions)+1))/2**n)

def cohort(players,start,games=GAMES,audit=GAMES):
    from game import deal,play
    from final_round_reservation import independent_replay
    from h186_count_certificate_standard import CountCertificateCharter
    from standard_champions import champion_standard
    if players not in SIZES or start not in STARTS[players]:
        raise ValueError('registered STANDARD count/seed only')
    if not (2<=games<=GAMES and 0<=audit<=games):
        raise ValueError('bad cohort or audit')
    arms={'champion':champion_standard(players),
          'h186_reference':CountCertificateCharter(
              players,'count_first_certificate'),
          'h292_dual':H292DualOpening(players)}
    results=Counter();examples={}
    for j in range(games):
        seed=start+j
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        wins={};histories={}
        for name,policy in arms.items():
            won,hist=play(hands,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            if j<audit:
                assert (independent_replay(hands,hist)>10)==won
                for ix,(_before,moves,_after) in enumerate(hist):
                    expected=tuple(s for s,h in enumerate(hands) if len(h)>ix)
                    assert tuple(s for s,_v in moves)==expected
            wins[name]=won;histories[name]=hist
            results[name+'_wins']+=int(won)
            results[name+'_first_both']+=int(hist[0][2]>2)
            results[name+'_first_unique_1']+=int(
                sum(v==1 for _,v in hist[0][1])==1)
        expected=tuple(arms['h292_dual'].tables[s][(
            hands[s].count(1),hands[s].count(2))] for s in range(players))
        observed=tuple(0 if v>2 else v for _,v in histories['h292_dual'][0][1])
        assert observed==expected,(seed,observed,expected)
        results['changed_first_vs_champion']+=int(
            histories['champion'][0]!=histories['h292_dual'][0])
        results['changed_first_vs_h186']+=int(
            histories['h186_reference'][0]!=histories['h292_dual'][0])
        for name in ('champion','h186_reference'):
            if wins['h292_dual'] and not wins[name]:
                results['rescue_vs_'+name]+=1
                examples.setdefault('rescue_vs_'+name,seed)
            if wins[name] and not wins['h292_dual']:
                results['regression_vs_'+name]+=1
                examples.setdefault('regression_vs_'+name,seed)
        if j%100==99:print('H292_PROGRESS',players,start,j+1,flush=True)
    p={name:paired_p(results['rescue_vs_'+name],
                      results['regression_vs_'+name])
       for name in ('champion','h186_reference')}
    obj=optimize(players)[1]
    report={'players':players,'start':start,'games':games,
            'counts':dict(sorted(results.items())),
            'paired_exact_p':p,'examples':examples,
            'mathematical_local_objective':{
                k:obj[k] for k in ('both_count','denominator','baseline')}}
    print('H292_COMPLETE '+json.dumps(report,sort_keys=True),flush=True)
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('players',type=int,choices=(4,5,6))
    p.add_argument('--start',type=int)
    p.add_argument('--games',type=int,default=GAMES)
    p.add_argument('--audit',type=int,default=GAMES)
    args=p.parse_args()
    if args.start is None:
        t,info=optimize(args.players)
        print('H292_EXACT '+json.dumps({
            **info,'best_response_checks':exact_best_response_audit(args.players),
            'tables':[{str(key):v for key,v in tab.items()} for tab in t]},
            sort_keys=True))
    else:
        cohort(args.players,args.start,args.games,args.audit)
