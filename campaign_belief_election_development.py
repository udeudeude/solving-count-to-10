"""Frozen independent DEVELOPMENT evaluation, not untouched championship qualification.

Parameters were chosen using only exploratory starts:
  FOUR 20700110000, 60 original deals;
  FIVE 20700120000, 150 original deals;
  SIX  20700130000, 150 original deals.
The two disjoint 300-deal blocks below were not used for parameter selection.
No post-hoc parameter retuning or other data leakage is allowed.
"""
from collections import Counter
from random import Random
import json, math, argparse
from game import deal, play
from campaign_belief_election import BeliefElection

PARAMS = {
  4:dict(phase=0,span=4,threshold=0.,multi=True,filler='high'),
  5:dict(phase=0,span=4,threshold=.3,multi=True,filler='high'),
  6:dict(phase=0,span=4,threshold=.3,multi=True,filler='high')
}
STARTS={n:(20702000000+n*100000,20702010000+n*100000)
        for n in (4,5,6)}
N=300

def audit(cards,hist,won,n):
    assert Counter(x for h in cards for x in h)==Counter(
        {v:3 for v in range(1,11)})
    assert tuple(map(len,cards))==((8,8,7,7) if n==4 else
                                  (30//n,)*n)
    assert len(hist)<=(7 if n==4 else 30//n)
    rem=[Counter(h) for h in cards]
    target=1
    for before,moves,after in hist:
        assert before==target
        assert tuple(s for s,x in moves)==tuple(range(n))
        for s,x in moves:
            assert rem[s][x]>=1
            rem[s][x]-=1
        freq=Counter(x for s,x in moves)
        while target<=10 and freq[target]==1:target+=1
        assert target==after
    assert won==(target>10)
    assert won or len(hist)==(7 if n==4 else 30//n)

def cohort(n,st,games=N):
    assert n in STARTS and st in STARTS[n] and 2<=games<=N
    new=BeliefElection(n,**PARAMS[n])
    old=lambda h,t,his,s,r:min(h)
    wins=Counter()
    flags={k:bytearray() for k in ('belief','lowest')}
    calibration={'mean_p_none':0.,'mean_real_none':0.,
                 'cases':0,'brier':0.}
    for i in range(games):
        cards=deal(n,Random(st+i))
        for label,policy in [('belief',new),('lowest',old)]:
            w,hist=play(cards,policy,Random(st+i+10000000),
                        trace=True,cards_per_turn=1)
            audit(cards,hist,w,n)
            wins[label]+=int(w)
            flags[label].append(int(w))
            if label=='belief' and hist:
                choices=dict(hist[0][1])
                before=hist[0][0]
                for seat in range(n):
                    own=Counter(cards[seat])
                    p0,p1,p2=new.probability_other_claims(
                        before,own,Counter(),seat,0)
                    event=int(all(x!=before for s,x in choices.items()
                                  if s!=seat))
                    calibration['mean_p_none']+=p0
                    calibration['mean_real_none']+=event
                    calibration['brier']+=(p0-event)**2
                    calibration['cases']+=1
    a,b=flags['belief'],flags['lowest']
    rescues=sum(x and not y for x,y in zip(a,b))
    regressions=sum(y and not x for x,y in zip(a,b))
    m=rescues+regressions
    exact_p=min(1.,2.*sum(math.comb(m,k) for k in
                range(min(rescues,regressions)+1))/2**m) if m else 1.
    return {
      'players':n,'seed_start':st,'games':games,'wins':dict(wins),
      'paired_vs_lowest':{'rescues':rescues,'regressions':regressions,
                          'p_two_sided':exact_p},
      'first_rank_other_claim_calibration':{
          k:(v/calibration['cases'] if k!='cases' else v)
          for k,v in calibration.items()},
      'flags_hex':{key:bytes(val).hex() for key,val in flags.items()},
      'independent_source_replay':True,
      'unseen_original_development':True,
      'exact_posterior_claim':False,
      'championship_holdouts_used':False
    }

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--players',type=int,choices=[4,5,6])
    parser.add_argument('--games',type=int,default=N)
    args=parser.parse_args()
    for n in ((args.players,) if args.players else (4,5,6)):
        for st in STARTS[n]:
            print('BELIEF_ELECTION_DEVELOPMENT',
                  json.dumps(cohort(n,st,args.games),sort_keys=True),
                  flush=True)
