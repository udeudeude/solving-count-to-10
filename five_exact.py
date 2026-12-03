"""Five-player exact public-posterior best response in the final two rounds.

Five players have six cards each and exactly two rounds remaining after
four mandatory simultaneous rounds. All earlier choices are attributable,
and each player follows the fixed, preagreed five-player champion through
round four. A single publicly designated player evaluates their two possible
penultimate plays by exact physical-weighted enumeration of all compatible
opponents' remaining cards. No actual hidden opponent hand enters the policy.

The posterior may contain at most C(8,2) C(6,2) C(4,2) = 2520
physical allocations, versus 113400 for the six-player analogue.

Run: python -m unittest -v test_five_exact
     python -u five_exact.py
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal,play
from public_inference import PublicInference
from exact_belief import candidate_pairs,prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from bayesian_endgame import paired


def five_champion():
    return PublicInference(5,"cycle","owner_certificate",3)


def five_scores(base,hand,target,history,player):
    """Exact physically weighted (wins[card0], wins[card1], total)."""
    if len(history)!=4 or len(hand)!=2 or hand[0]==hand[1]:
        raise ValueError("requires five-player penultimate two-choice state")
    publicly_played=Counter(v for _, moves, _ in history for _,v in moves)
    residual=tuple(3-publicly_played[v] for v in range(1,11))
    owned=Counter(hand)
    pool=tuple(residual[v-1]-owned[v] for v in range(1,11))
    assert min(pool)>=0 and sum(pool)==8
    candidates=candidate_pairs([v for v in range(1,11) for _ in range(pool[v-1])])
    others=tuple(p for p in range(5) if p!=player)
    options=[]
    for p in others:
        pair_choices=[]
        for v,w in candidates:
            if not prior_play_compatible(base,(v,w),history,p):
                continue
            choice=base((v,w),target,history,p,Random(0))
            assert choice in (v,w)
            pair_choices.append((v-1,w-1,choice-1))
        if not pair_choices:
            raise AssertionError("actual public transcript has no compatible world")
        options.append(tuple(pair_choices))

    zero=(0,)*10
    @lru_cache(maxsize=None)
    def calc(i,left,plays):
        if i==4:
            assert not any(left)
            x=[]
            for action in hand:
                c=list(plays)
                c[action-1]+=1
                x.append(int(win_from_fourth(target,tuple(c),residual)))
            return (x[0],x[1],1)
        s0=s1=total=0
        for a,b,m in options[i]:
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            weight=comb(left[a],2) if a==b else left[a]*left[b]
            left2=list(left); left2[a]-=1; left2[b]-=1
            plays2=list(plays); plays2[m]+=1
            q0,q1,qn=calc(i+1,tuple(left2),tuple(plays2))
            s0+=weight*q0; s1+=weight*q1; total+=weight*qn
        return (s0,s1,total)

    w0,w1,total=calc(0,pool,zero)
    if not 0<total<=2520:
        raise AssertionError(("bad posterior normalizer",total))
    return (w0,w1,total)


@dataclass(frozen=True)
class FiveExact:
    base: object
    seat_mode: str="target" # target or zero

    def __call__(self,hand,target,history,player,rng):
        old=self.base(hand,target,history,player,rng)
        if len(history)!=4 or len(hand)!=2 or hand[0]==hand[1]:
            return old
        if self.seat_mode=="target" and player!=(target-1)%5:
            return old
        if self.seat_mode=="zero" and player!=0:
            return old
        w0,w1,_=five_scores(self.base,hand,target,history,player)
        value={hand[0]:w0,hand[1]:w1}
        if value[hand[0]]==value[hand[1]]:
            return old
        return hand[0] if w0>w1 else hand[1]


def cohort(start,n,policies,audit=0):
    scores={k:bytearray(n) for k in policies}
    for i in range(n):
        seed=start+i
        hands=deal(5,Random(seed))
        for name,policy in policies.items():
            if i<audit:
                won,hist=play(hands,policy,Random(seed+10000000),trace=True)
                assert (independent_replay(hands,hist)>10)==won
            else:
                won=play(hands,policy,Random(seed+10000000))
            scores[name][i]=won
    return scores


def run():
    base=five_champion()
    policies={
       "old":base,
       "exact_target":FiveExact(base,"target"),
       "exact_zero":FiveExact(base,"zero"),
    }
    # The target-seat candidate is preselected mathematically; the zero-seat
    # control tests whether that role designation matters. No holdout tuning.
    for start in (82000000,82100000):
        obs=cohort(start,10000,policies,audit=100)
        print("FIVE_EXACT_COHORT",start,10000,{k:sum(v) for k,v in obs.items()},flush=True)
        for name in ("exact_target","exact_zero"):
            print("PAIRED",start,name,paired(obs[name],obs["old"]),flush=True)
            seed=next((start+i for i,(a,b) in enumerate(zip(obs[name],obs["old"]))
                       if not a and b),None)
            print("REGRESSION",start,name,seed,flush=True)
    print("COMPLETE FIVE EXACT",flush=True)


if __name__=="__main__":
    run()
