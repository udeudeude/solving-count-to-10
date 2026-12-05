"""FIVE STANDARD: nominate ONE exact terminal responder using only public plays.

The known ConditionedFifth always optimizes a particular publicly nominated
fifth expert. A separate exact oracle showed many missed five-player endings
could be rescued by changing a DIFFERENT single seat. This predeclared
development experiment asks whether public history predicts which one player
should receive the additional best-response computation.

Every nomination is computed from (target, attributable public history) only.
The opening remains the established early shield with private blocker and
FifthFive. The selected seat uses its OWN two-card hand and a properly
policy-conditioned exact posterior; everyone else follows that shield.
This is simultaneous one-card play, not a meeting or hand reveal.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from game import deal,play
from fifth_five import fifth_seat
from policy_conditioned_posterior import (
    actual_shield,ConditionedFifth,PolicyConditionedPosterior)
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

MODES=("fifth","cycle_owner","next_owner","collision_max",
       "collision_min","obsolete_max","obsolete_min")


def public_seat_five(history,mode):
    if len(history)!=4 or mode not in MODES:
        raise ValueError("public 5-player nomination requires four rounds and a mode")
    target=history[-1][2]
    if mode=="fifth":
        return fifth_seat(target)
    if mode=="cycle_owner":
        return (target-1+len(history))%5
    if mode=="next_owner":
        return (target+len(history))%5
    collisions=Counter()
    obsolete=Counter()
    for _before,moves,_after in history:
        freq=Counter(v for _p,v in moves)
        for p,v in moves:
            collisions[p]+=freq[v]>1
            obsolete[p]+=v<target
    if mode=="collision_max":
        return max(range(5),key=lambda p:(collisions[p],-p))
    if mode=="collision_min":
        return min(range(5),key=lambda p:(collisions[p],p))
    if mode=="obsolete_max":
        return max(range(5),key=lambda p:(obsolete[p],-p))
    if mode=="obsolete_min":
        return min(range(5),key=lambda p:(obsolete[p],p))
    raise AssertionError("unknown mode")


@dataclass(frozen=True)
class DynamicFifth:
    reference: object
    mode: str

    def __post_init__(self):
        if self.mode not in MODES: raise ValueError("unknown 5-player nomination")

    def __call__(self,hand,target,history,player,rng):
        old=self.reference(hand,target,history,player,rng)
        if (len(history)!=4 or len(hand)!=2 or hand[0]==hand[1]
                or player!=public_seat_five(tuple(history),self.mode)):
            return old
        shown=Counter(v for _before,moves,_after in history for _p,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return old
        model=PolicyConditionedPosterior(5,self.reference,hand,history,player)
        a,b,n=model.scores()
        if n<=0:raise AssertionError("actual history lacks physical posterior")
        if hand[0]==old and b>a:return hand[1]
        if hand[1]==old and a>b:return hand[0]
        return old


def cohort(start,count,audit=18):
    if count<2:raise ValueError("need paired deals")
    base=actual_shield(5)
    arms={"shield":base, "conditioned":ConditionedFifth(base)}
    arms.update((m,DynamicFifth(base,m)) for m in MODES)
    wins={k:bytearray(count) for k in arms}
    nominated=Counter()
    changed=Counter()
    first={}
    for i in range(count):
        seed=start+i
        hands=deal(5,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,h=play(hands,policy,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
            wins[name][i]=won
            traces[name]=h
            if i<audit:
                assert (independent_replay(hands,h)>10)==won,(name,seed)
                assert all(tuple(p for p,_v in moves)==tuple(range(5))
                           for _t,moves,_next in h)
        reference=traces["shield"]
        if len(reference)<=4:continue
        public=reference[:4]
        assert traces["conditioned"][:4]==public,seed
        assert (wins["fifth"][i],traces["fifth"])==(
            wins["conditioned"][i],traces["conditioned"]),(
            "dynamic fixed fifth must equal incumbent exact response",seed)
        for name in MODES:
            assert traces[name][:4]==public,(name,seed)
            chosen=public_seat_five(public,name)
            nominated[(name,chosen)]+=1
            changed[name]+=traces[name]!=reference
            for ref in ("conditioned","shield"):
                if wins[name][i] and not wins[ref][i]:
                    first.setdefault((name,ref,"rescued"),seed)
                if wins[ref][i] and not wins[name][i]:
                    first.setdefault((name,ref,"regressed"),seed)
        if i<audit:
            residual=[list(h) for h in hands]
            for _before,moves,_after in public:
                for p,v in moves:residual[p].remove(v)
            for name in MODES:
                seat=public_seat_five(public,name)
                posterior=PolicyConditionedPosterior(
                    5,base,residual[seat],public,seat)
                assert posterior.supports(residual),(
                    "nominated player's actual world excluded",name,seed)
    print("DYNAMIC_FIFTH",start,count,
          "wins",{k:sum(v) for k,v in wins.items()},
          "nominations",{str(k):v for k,v in sorted(nominated.items())},
          "changed",dict(changed),"first",
          {str(k):v for k,v in first.items()},flush=True)
    for name in MODES:
        for ref in ("conditioned","shield"):
            r,l,d,h=paired(wins[name],wins[ref])
            print("DYNAMIC_FIFTH_PAIRED",start,count,name,"versus",ref,
                  "rescues",r,"regressions",l,"delta_pp",round(d,6),
                  "half95_pp",round(h,6),flush=True)
    return wins


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=18)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
