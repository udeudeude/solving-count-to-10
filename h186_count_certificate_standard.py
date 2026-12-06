"""H186: exact private rank-one multiplicity certificates and physical tests.

Live policy sees only own cards, seat, current target and public history.
No omniscient oracle ever selects a live action.
"""
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random
import argparse
from game import deal,play
from standard_champions import pre_h191_standard
from h134_prefix_ceiling_standard import CUT,omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only,fatal_public_rank
from last_copy_shield_standard import paired
from final_round_reservation import independent_replay

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
CHARTERS={4:(0,),5:(0,),6:(0,1)}
EXPECTED={4:3108,5:2836,6:2560}
MODES=('count_first','count_first_certificate',
       'count_rotate','count_rotate_certificate','duplicate_only')


def count_only_optimum(players):
    """Optimize every fixed seat-specific rule conditional only on count of 1s.

    If one seat owns all three rank ones, claiming is optimal.
    For fixed singleton-holder bits, duplicate-holder bits optimize separately.
    Thus only 2**players singleton-bit patterns need exhaustive search.
    """
    sizes=SIZES[players]
    all_in_one=sum(comb(s,3) for s in sizes)
    best=-1
    solutions=[]
    for x1 in product((0,1),repeat=players):
        x2=[]
        pair_one=0
        for i in range(players):
            claim=sum(comb(sizes[i],2)*sizes[j]*(1-x1[j])
                      for j in range(players) if j!=i)
            abstain=sum(comb(sizes[i],2)*sizes[j]*x1[j]
                        for j in range(players) if j!=i)
            x2.append(int(claim>=abstain))
            pair_one+=max(claim,abstain)
        three_holders=sum(sizes[i]*sizes[j]*sizes[k]
                          for i,j,k in combinations(range(players),3)
                          if x1[i]+x1[j]+x1[k]==1)
        val=all_in_one+pair_one+three_holders
        if val>best:
            best=val
            solutions=[]
        if val==best:
            solutions.append((tuple(x1),tuple(x2)))
    return best,tuple(solutions)


def brute_count_policy(players,one_seats,two_seats):
    """Separate 4,060-rank-one-position enumerator for a fixed count policy."""
    places=tuple(i for i,n in enumerate(SIZES[players]) for _ in range(n))
    n=0
    for a,b,c in combinations(range(30),3):
        counts=Counter((places[a],places[b],places[c]))
        claims=sum((copies>=2 and i in two_seats) or
                   (copies==1 and i in one_seats)
                   for i,copies in counts.items())
        n+=int(claims==1)
    return n


class CountCertificateCharter:
    def __init__(self,players,mode):
        if players not in SIZES or mode not in MODES:
            raise ValueError('4/5/6 one-card STANDARD and frozen H186 mode only')
        self.players=players
        self.mode=mode
        self.reference=pre_h191_standard(players)

    def charter(self,round_number):
        first=CHARTERS[self.players]
        if self.mode.startswith('count_rotate'):
            return tuple((round_number*len(first)+j)%self.players
                         for j in range(len(first)))
        return first

    def __call__(self,hand,target,history,seat,rng):
        if len(history)>=CUT[self.players]:
            return min(hand)  # Never reuse champion's incompatible posterior.
        copies=hand.count(1)
        if target==1 and copies and 'certificate' in self.mode:
            spent=sum(v==1 for _before,moves,_after in history
                      for _p,v in moves)
            if spent==2:return 1
        usual=self.reference(hand,target,history,seat,rng)
        if target!=1 or not copies:
            return usual
        if not history or self.mode.startswith('count_rotate'):
            if self.mode=='duplicate_only':
                return 1 if copies>=2 else usual
            if copies>=2 or seat in self.charter(len(history)):
                return 1
            if usual==1:
                options=sorted(set(hand)-{1})
                assert options
                counts=Counter(hand)
                duplicate=[v for v in options if counts[v]>=2]
                return duplicate[0] if duplicate else options[-1]
        return usual


def cohort(players,start,n,audit=5):
    if players not in SIZES or n<2 or not 0<=audit<=n:
        raise ValueError('invalid 4/5/6 physical cohort')
    arms={'champion':pre_h191_standard(players)}
    arms.update({m:CountCertificateCharter(players,m) for m in MODES})
    feasible={m:bytearray(n) for m in arms}
    first_unique=Counter()
    first_changed=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        hist={}
        for name,rule in arms.items():
            target,public,resid=opening_only(hands,players,rule)
            possible=omniscient_two_rounds(target,resid)
            assert not fatal_public_rank(target,public) or not possible
            feasible[name][i]=int(possible)
            hist[name]=public
            first_unique[name]+=int(sum(v==1 for _p,v in public[0][1])==1)
            if i<audit:
                won,trace=play(hands,rule,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                assert trace[:len(public)]==public
                assert (independent_replay(hands,trace)>10)==won
                assert not won or possible
        for mode in MODES:
            if mode!='duplicate_only':
                actual=sum(v==1 for _p,v in hist[mode][0][1])
                intended=sum((hand.count(1)>=2 or
                              hand.count(1)==1 and seat in CHARTERS[players])
                             for seat,hand in enumerate(hands))
                assert actual==intended,(players,mode,seed,actual,intended)
            first_changed[mode]+=int(hist[mode][0]!=hist['champion'][0])
            if feasible[mode][i] and not feasible['champion'][i]:
                witnesses.setdefault(mode+'_rescue',seed)
            if feasible['champion'][i] and not feasible[mode][i]:
                witnesses.setdefault(mode+'_loss',seed)
        if (i+1)%500==0:print('H186_PROGRESS',players,start,i+1,flush=True)
    print('H186_RESULT',players,start,n,'feasible',
          {m:sum(v) for m,v in feasible.items()},
          'first_rank_one_unique',dict(first_unique),
          'first_changed',dict(first_changed),'witness',witnesses,flush=True)
    for m in MODES:
        r,l,d,h=paired(feasible[m],feasible['champion'])
        print('H186_PAIRED',players,start,m,'rescues',r,'regressions',l,
              'delta_pp',round(d,6),'half95_pp',round(h,6),flush=True)
    return feasible


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('players',type=int,choices=(4,5,6))
    p.add_argument('start',type=int)
    p.add_argument('count',type=int)
    p.add_argument('--audit',type=int,default=5)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
