"""H638: original physical SIX whole-game trial, H637 parity filler opening.

Private action knows ONLY own hand, seat, public attributable history and
predeal role charter. Fourth-round original 30-card Bayesian table strictly
conditions on H638's altered first THREE rows, never borrowed from H196.
"""
from dataclasses import dataclass
from collections import Counter
from functools import lru_cache
from math import comb
from random import Random
import argparse,json
from game import deal,play
from final_round_reservation import independent_replay
from h637_tiered_filler_information import first_action
from standard_champions import champion_standard,pre_h191_standard,pre_h126_six
from h314_six_collision_firewall import H314CoherentSix
from h348_single_nominee_safe_chart_six import H348CoherentSix
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible

SEEDS=(20644060000,20644160000)
GAMES=300
CAP=10000

@dataclass(frozen=True)
class H638Opening:
    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<6:raise ValueError('six active seats and own physical hand')
        if not history:
            if target!=1:raise AssertionError('initial target')
            counts=tuple(hand.count(r) for r in range(1,11))
            return first_action(counts,seat,6,'alternating')
        if len(history)<3:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)

@lru_cache(maxsize=200)
def h638_plan(public):
    if len(public)!=3:raise ValueError('three public rounds for SIX')
    return exact_public_team_plan_six(tuple(public),CAP,2,'best',
           'h638_tiered_alternating','initial','portfolio')

@dataclass(frozen=True)
class H638CoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        opening=H638Opening()
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,stats=h638_plan(tuple(history))
        if not tables:
            return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(('H638 own residual pair missing from changed-policy posterior',seat,own))
        if not 0<=stats[1]<=stats[2]<=mass:
            raise AssertionError('H638 team-plan original physical mass invalid')
        action=tables[seat][own]
        if action not in hand:raise AssertionError('illegal posterior action')
        return action

def exact_p(r,l):
    m=r+l
    return min(1.,2*sum(comb(m,k) for k in range(min(r,l)+1))/2**m) if m else 1.

def cohort(start,games=GAMES):
    if start not in SEEDS or not 2<=games<=GAMES:
        raise ValueError('frozen independent original SIX development cohorts')
    flags={k:bytearray() for k in ('H196','H314_low','H348_conserve','H638_alternating')}
    stats=Counter();examples={}
    for i in range(games):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
        arms={'H196':champion_standard(6),'H314_low':H314CoherentSix('low'),
              'H348_conserve':H348CoherentSix('conserve'),'H638_alternating':H638CoherentSix()}
        histories={}
        for name,policy in arms.items():
            won,hist=play(hands,policy,Random(seed+10000000),cards_per_turn=1,trace=True)
            assert (independent_replay(hands,hist)>10)==won
            assert len(hist)<=5 and (won or len(hist)==5)
            assert all(tuple(seat for seat,_value in moves)==tuple(range(6))
                       for _before,moves,_after in hist)
            flags[name].append(int(won));histories[name]=hist
            first=Counter(v for _seat,v in hist[0][1])
            stats[name+':future_rank_extinct']+=int(any(first[r]==3 for r in range(4,11)))
            stats[name+':first_through4']+=int(hist[0][2]>=5)
            stats[name+':first_through3']+=int(hist[0][2]>=4)
        alt=histories['H638_alternating']
        if len(alt)>3 and alt[2][2]<=10:
            public=tuple(alt[:3])
            tables,mass,info=h638_plan(public)
            stats['H638:terminal_eligible']+=int(bool(tables))
            stats['H638:capped']+=int(not tables and info[0]>CAP)
            if tables:
                remain=[list(h) for h in hands]
                for _before,moves,_after in public:
                    for seat,v in moves:remain[seat].remove(v)
                for seat,hand in enumerate(remain):
                    own=tuple(sorted(hand))
                    assert own in tables[seat]
                    assert prior_play_compatible(H638Opening(),own,public,seat)
                    assert tables[seat][own]==dict(alt[3][1])[seat]
        for old in ('H196','H314_low','H348_conserve'):
            newer,incumbent=flags['H638_alternating'][-1],flags[old][-1]
            stats[old+':rescues']+=int(newer and not incumbent)
            stats[old+':regressions']+=int(incumbent and not newer)
            if newer and not incumbent:examples.setdefault(old+':rescue',seed)
            if incumbent and not newer:examples.setdefault(old+':regression',seed)
        if (i+1)%50==0:
            print('H638_PROGRESS',start,i+1,{k:sum(v) for k,v in flags.items()},flush=True)
    pair={old:{'rescues':stats[old+':rescues'],
               'regressions':stats[old+':regressions'],
               'exact_two_sided_p':exact_p(stats[old+':rescues'],stats[old+':regressions'])}
          for old in ('H196','H314_low','H348_conserve')}
    result={'players':6,'start':start,'games':games,
            'wins':{name:sum(flag) for name,flag in flags.items()},
            'paired_H638_vs':pair,'stats':dict(stats),
            'flags_hex':{name:bytes(flag).hex() for name,flag in flags.items()},
            'first_witnesses':examples,'all_original_physical_replay':True,
            'posterior_conditioned_on_H638_actual_public_opening':True,
            'championship_holdouts_used':False}
    print('H638_COMPLETE '+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--start',type=int,choices=SEEDS,required=True)
    p.add_argument('--games',type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games)
