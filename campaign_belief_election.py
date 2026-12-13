"""Experimental physical-occupancy Bayesian coalition election for Count to 10.

Original 30 cards, 4/5/6 legal one-card standard. The rank-marginal
hypergeometric posterior is EXACT in the first row but only an approximation
after any public actions: action-policy selection is then ignored. This is
explicitly a new prospective-policy learner, not a calibrated exact posterior
nor a qualified champion. All live actions use own hand and public history only.
"""
from collections import Counter
from itertools import product
from math import comb
from random import Random
from game import deal,play

ROUNDS={4:7,5:6,6:5}

class BeliefElection:
    def __init__(self,players,phase=0,span=3,threshold=0.0,multi=True,filler='high'):
        self.n=players
        self.phase=phase
        self.span=span
        self.threshold=threshold
        self.multi=multi
        self.filler=filler
        assert players in ROUNDS and filler in ('high','low') and 1<=span<=5

    def nominees(self,rnd,rank):
        # PREDEAL election. The role is public and independent of private cards.
        return ((rank-1+rnd+self.phase)%self.n,)

    def probability_other_claims(self,rank,own,shown,seat,round_index):
        """Exact first-row probability of 0 or 1 other elected claims.

        Enumerate marginal allocations of surviving physical copies among
        other seats, weighted by seat-capacity hypergeometric coefficients.
        After the first public row this is deliberately NOT policy-conditioned.
        """
        others=[s for s in range(self.n) if s!=seat]
        caps=[(8 if s<2 else 7) if self.n==4 else 30//self.n
              for s in others]
        caps=[c-round_index for c in caps]
        m=3-shown[rank]-own[rank]
        if m<0:raise ValueError('physical deck contradiction')
        total=sum(caps)
        if m>total:raise ValueError('insufficient seat slots')
        denom=comb(total,m)
        probs=[0.0,0.0,0.0]
        nominated=set(self.nominees(round_index,rank))
        def visit(i,left,counts,weight):
            if i==len(others):
                if left:return
                elected=sum((k>=1 and s in nominated) or
                            (self.multi and k>=2)
                            for s,k in zip(others,counts))
                probs[min(2,elected)]+=weight/denom
                return
            cap=caps[i]
            for k in range(min(left,cap)+1):
                visit(i+1,left-k,counts+(k,),weight*comb(cap,k))
        visit(0,m,(),1)
        if abs(sum(probs)-1)>1e-8:raise AssertionError(probs)
        return probs

    def __call__(self,hand,target,history,seat,rng):
        mine=Counter(hand)
        shown=Counter(x for _b,m,_a in history for _s,x in m)
        rnd=len(history)
        horizon=ROUNDS[self.n]-rnd
        # Prefer an obsolete discard when the current candidate has no
        # credible individual contribution; protect the last useful copy.
        old=[r for r in mine if r<target]
        discard=(min if self.filler=='low' else max)(old) if old else None
        choices=[]
        for r in mine:
            if r<target or r>=target+self.span:continue
            if shown[r]+mine[r]>3:raise ValueError('impossible own/public cards')
            p0,p1,p2=self.probability_other_claims(r,mine,shown,seat,rnd)
            # Difference in probability of exactly one claim if seat plays
            # rank r rather than abstaining is p0-p1. Only use public-level
            # physical marginal belief, never another actual hand.
            marginal=p0-p1
            scarcity=(3-shown[r])
            # Don't prematurely spend the last unshown copy of future r.
            if r>target and scarcity==1:continue
            if r==target and mine[r]==scarcity:marginal+=1.0
            # Target counting is essential, consecutive ranks useful too.
            score=marginal*(0.74**(r-target))
            if r>target:score-=0.17/(scarcity)
            if r==target and horizon<=2:score+=0.15
            choices.append((score,-r,r))
        choices.sort(reverse=True)
        if choices and choices[0][0]>self.threshold:
            return choices[0][-1]
        if discard is not None:return discard
        # Future-stock conservation; use most-redundant rather than singletons.
        alternatives=sorted(mine,key=lambda r:(-(mine[r]-(3-shown[r]-mine[r])),
                                               -r if self.filler=='high' else r))
        return alternatives[0]

def report(n,start,count,params):
    arms={'belief':BeliefElection(n,**params),
          'naive_low':lambda h,t,his,s,r:min(h)}
    stats={k:0 for k in arms}
    flags={k:[] for k in arms}
    for i in range(count):
        cards=deal(n,Random(start+i))
        for name,policy in arms.items():
            w=play(cards,policy)
            flags[name].append(int(w));stats[name]+=w
    return stats,flags
