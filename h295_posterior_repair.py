"""H295: publicly appointed round-two target repair after H292's private opening.

This is a fully executable (but deliberately modest) TWO-ROUND protocol for
4/5/6 STANDARD. Original deck hypergeometric weights are conditioned on the
COARSENED public first-turn transcript (1, 2, other), rather than revealing
any opponents' hands. Ignoring the numerical identity of >2 cards is deliberate:
the resulting posterior is exact for that coarsened sigma-field, not the full
public-history likelihood. Complete-game results, not local scores, decide.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb
from random import Random

from h292_dual_opening import (SIZES, STARTS as OLD_STARTS, worlds,
                                optimize, H292DualOpening, paired_p)

STARTS={4:(2040950400,2040951400),5:(2040950500,2040951500),
        6:(2040950600,2040951600)}
GAMES=300
COLLISION_PENALTY=2

@lru_cache(maxsize=10000)
def conditioned_worlds(players, projected):
    """Exact integer conditional masses for the projected public actions.

    Higher-rank actions are deliberately mapped to 0; their exact rank may
    carry extra information NOT modeled here. No real hidden hands enter.
    """
    if players not in SIZES or len(projected)!=players:
        raise ValueError('invalid public projected first-turn transcript')
    if any(a not in (0,1,2) for a in projected):
        raise ValueError('invalid projected action')
    tables=optimize(players)[0]
    rows=tuple((counts,weight) for counts,weight in worlds(players)
               if all(tables[seat][counts[seat]]==projected[seat]
                      for seat in range(players)))
    if not rows:
        raise ValueError('impossible first-turn transcript under codebook')
    return rows

def score_subset(rows,projected,target,claimants,penalty=COLLISION_PENALTY):
    """Return success, collision, silent exact integer physical masses.

    Private monopoly certificates are applied in every hypothetical deal.
    """
    remaining=3-projected.count(target)
    success=collision=silent=0
    for counts,mass in rows:
        local=[c[target-1]-(projected[s]==target)
               for s,c in enumerate(counts)]
        assert min(local)>=0 and sum(local)==remaining
        claim=sum(bool(c) and (s in claimants or c==remaining)
                  for s,c in enumerate(local))
        if claim==1:success+=mass
        elif claim>1:collision+=mass
        else:silent+=mass
    assert success+collision+silent==sum(w for _,w in rows)
    return success,collision,silent

@lru_cache(maxsize=10000)
def public_claimants(players,projected,target):
    """Exact coarsened-posterior optimizer, exhaustive 2**n public roles.

    Score = unique target probability minus twice collision probability.
    Ties choose fewer owners, then the lexicographically smallest seat mask.
    """
    rows=conditioned_worlds(players,projected)
    if target not in (1,2):
        raise ValueError('only early target 1 or 2 uses repair')
    choices=[]
    for mask in range(1<<players):
        seats=tuple(i for i in range(players) if mask>>i&1)
        hit,collision,silent=score_subset(rows,projected,target,seats)
        choices.append((hit-COLLISION_PENALTY*collision,
                        -len(seats),-mask,seats,hit,collision,silent))
    value=max(choices)
    seats=value[3]
    zero=score_subset(rows,projected,target,())
    assert value[0]>=zero[0]-COLLISION_PENALTY*zero[1]
    return seats,{'mass':sum(w for _,w in rows),'hit':value[4],
                  'collision':value[5],'silent':value[6],
                  'no_owner_hit':zero[0],
                  'no_owner_collision':zero[1],
                  'exact_objective':value[0]}

class H295PosteriorRepair:
    def __init__(self,players):
        if players not in SIZES:raise ValueError('4/5/6 STANDARD only')
        self.players=players
        self.opening=H292DualOpening(players)

    def __call__(self,hand,target,history,seat,rng):
        if not history:
            return self.opening(hand,target,history,seat,rng)
        if len(history)!=1 or target not in (1,2):
            return self.opening.fallback(hand,target,history,seat,rng)
        projected=tuple(0 if v>2 else v for _seat,v in history[0][1])
        owners,_=public_claimants(self.players,projected,target)
        spent=sum(v==target for _before,moves,_after in history
                  for _s,v in moves)
        remaining=3-spent
        if target in hand and (seat in owners or
                               (remaining>0 and hand.count(target)==remaining)):
            return target
        suggested=self.opening.fallback(hand,target,history,seat,rng)
        if suggested!=target:return suggested
        # A player not nominated cannot claim this target except if it holds
        # ALL surviving copies (handled above). Physical alternatives always
        # exist in round 2 because a rank has at most three original copies.
        alternatives=sorted(set(hand)-{target})
        if not alternatives:raise AssertionError('round-two suppression impossible')
        obsolete=[v for v in alternatives if v<target]
        if obsolete:return obsolete[0]
        duplicates=[v for v in alternatives if hand.count(v)>=2]
        return duplicates[0] if duplicates else alternatives[-1]

def cohort(players,start,games=GAMES,audit=GAMES):
    from game import deal,play
    from standard_champions import champion_standard
    from final_round_reservation import independent_replay
    from h186_count_certificate_standard import CountCertificateCharter
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError('not a frozen cohort')
    if not (2<=games<=GAMES and 0<=audit<=games):raise ValueError('bad size')
    policies={'champion':champion_standard(players),
              'h186':CountCertificateCharter(players,'count_first_certificate'),
              'h292':H292DualOpening(players),
              'h295':H295PosteriorRepair(players)}
    results=Counter(); examples={}
    for ix in range(games):
        seed=start+ix
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        wins={};history={}
        for name,policy in policies.items():
            won,tr=play(hands,policy,Random(seed+10000000),
                        cards_per_turn=1,trace=True)
            wins[name]=won;history[name]=tr
            results[name+'_wins']+=int(won)
            results[name+'_first_unique_1']+=int(
                sum(v==1 for _,v in tr[0][1])==1)
            results[name+'_first_both']+=int(tr[0][2]>2)
            if ix<audit:
                assert (independent_replay(hands,tr)>10)==won
                for j,(_before,moves,_after) in enumerate(tr):
                    assert tuple(s for s,_ in moves)==tuple(
                        s for s,h in enumerate(hands) if len(h)>j)
        assert history['h292'][0]==history['h295'][0]
        results['second_changed_vs_h292']+=int(
            len(history['h292'])>=2 and
            history['h292'][1]!=history['h295'][1])
        for base in ('champion','h186','h292'):
            if wins['h295'] and not wins[base]:
                results['rescue_vs_'+base]+=1
                examples.setdefault('rescue_vs_'+base,seed)
            elif wins[base] and not wins['h295']:
                results['regression_vs_'+base]+=1
                examples.setdefault('regression_vs_'+base,seed)
        if (ix+1)%100==0:
            print('H295_PROGRESS',players,start,ix+1,flush=True)
    p={base:paired_p(results['rescue_vs_'+base],
                     results['regression_vs_'+base])
       for base in ('champion','h186','h292')}
    report={'players':players,'start':start,'games':games,
            'counts':dict(sorted(results.items())),
            'paired_exact_p':p,'examples':examples}
    print('H295_COMPLETE '+json.dumps(report,sort_keys=True),flush=True)
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('players',type=int,choices=(4,5,6))
    parser.add_argument('--start',type=int)
    parser.add_argument('--games',type=int,default=GAMES)
    parser.add_argument('--audit',type=int,default=GAMES)
    args=parser.parse_args()
    if args.start is None:
        for symbol in product((0,1,2),repeat=args.players):
            try:
                data=conditioned_worlds(args.players,symbol)
            except ValueError:continue
            for target in (1,2):
                owners,info=public_claimants(args.players,symbol,target)
                print('H295_PUBLIC '+json.dumps({'players':args.players,
                    'projected':symbol,'target':target,'owners':owners,
                    **info},sort_keys=True))
    else:cohort(args.players,args.start,args.games,args.audit)
