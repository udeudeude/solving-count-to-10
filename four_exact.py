"""Four-player exact final-two-round private belief with uneven hands.

In the standard 30-card game four players initially receive 8,8,7,7
cards. After six rounds all four have played six cards, leaving 2,2,1,1.
The last two rounds reveal four cards, then two cards. Given one of the
two remaining two-card players' own hand and the prior attributable
public transcript, at most C(4,2)*C(2,1)=12 physical-card allocations
are possible for the other three players' four hidden cards.

One nominated player among seats 0 and 1 selects the penultimate card
maximizing exact posterior victory probability, assuming teammates
continue the preagreed public-absence champion. Does not see real
opponents' hands. Disjoint validation cohorts frozen before testing.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from random import Random

from game import deal,play
from exact_belief import candidate_pairs,prior_play_compatible
from exact_expectation import win_from_fourth
from free_absence import FreeAbsence
from final_round_reservation import independent_replay
from bayesian_endgame import paired


def champion():
    return FreeAbsence(4,1,"all")


def four_scores(base,hand,target,history,player):
    if len(history)!=6 or len(hand)!=2 or hand[0]==hand[1] or player not in (0,1):
        raise ValueError("requires eligible four-player penultimate-round state")
    used=Counter(v for _,moves,_ in history for _,v in moves)
    alive=tuple(3-used[v] for v in range(1,11))
    own=Counter(hand)
    available=tuple(alive[v-1]-own[v] for v in range(1,11))
    assert min(available)>=0 and sum(available)==4
    others=tuple(p for p in range(4) if p!=player)
    pairs=candidate_pairs([v for v in range(1,11) for _ in range(available[v-1])])
    values=tuple(v for v in range(1,11) if available[v-1])
    opts=[]
    for p in others:
        available_hands=pairs if p in (0,1) else tuple((v,) for v in values)
        legal=[]
        for choice in available_hands:
            if not prior_play_compatible(base,choice,history,p):
                continue
            move=base(choice,target,history,p,Random(0))
            assert move in choice
            legal.append((tuple(v-1 for v in choice),move-1))
        if not legal:
            raise AssertionError("no compatible public history allocations")
        opts.append(tuple(legal))
    zero=(0,)*10

    @lru_cache(maxsize=None)
    def visit(i,remaining,played):
        if i==3:
            assert not any(remaining)
            won=[]
            for move in hand:
                now=list(played)
                now[move-1]+=1
                won.append(int(win_from_fourth(target,tuple(now),alive)))
            return won[0],won[1],1
        w0=w1=norm=0
        for values,move in opts[i]:
            cnt=Counter(values)
            if any(remaining[v]<n for v,n in cnt.items()):
                continue
            ways=1
            left=list(remaining)
            for v,n in cnt.items():
                ways*=comb(left[v],n)
                left[v]-=n
            now=list(played);now[move]+=1
            a,b,total=visit(i+1,tuple(left),tuple(now))
            w0+=ways*a;w1+=ways*b;norm+=ways*total
        return w0,w1,norm
    answer=visit(0,available,zero)
    if not 0<answer[2]<=12:
        raise AssertionError(("bad conditional posterior",answer))
    return answer


@dataclass(frozen=True)
class FourExact:
    base:object
    chosen_seat:int=0  # seat 0 or 1; only these have two cards in round 7

    def __call__(self,hand,target,history,player,rng):
        old=self.base(hand,target,history,player,rng)
        if len(history)!=6 or len(hand)!=2 or hand[0]==hand[1]:
            return old
        if player!=self.chosen_seat:
            return old
        a,b,_=four_scores(self.base,hand,target,history,player)
        if a==b:
            return old
        return hand[0] if a>b else hand[1]


def run():
    base=champion()
    policies={"old":base,"seat0_exact":FourExact(base,0),
              "seat1_exact":FourExact(base,1)}
    for start in (83000000,83100000):
        scores={k:bytearray(10000) for k in policies}
        for i in range(10000):
            seed=start+i
            hands=deal(4,Random(seed))
            for name,policy in policies.items():
                if i<100:
                    won,trace=play(hands,policy,trace=True)
                    assert (independent_replay(hands,trace)>10)==won
                else:
                    won=play(hands,policy)
                scores[name][i]=won
        print("FOUR_EXACT_COHORT",start,{k:sum(v) for k,v in scores.items()},flush=True)
        for name in ("seat0_exact","seat1_exact"):
            print("PAIRED",name,paired(scores[name],scores["old"]),flush=True)
            bad=next((start+i for i,(a,b) in enumerate(zip(scores[name],scores["old"]))
                       if not a and b),None)
            print("REGRESSION",name,bad,flush=True)
    print("COMPLETE FOUR EXACT",flush=True)


if __name__=="__main__":
    run()
