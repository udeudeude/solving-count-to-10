"""Two serially designed but SIMULTANEOUS exact FOUR late specialists.

The first long-hand expert chooses an exact seventh-round best response
to NeutralCutFour. The second long-hand expert then best-responds to
the FIXED first expert's own-pair-contingent policy. Every hypothetical
opponent hand comes from the 12-world public physical posterior, never
from actual unseen cards. No discussion once dealt.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from late_four_specialist import (
    LateFourSpecialist, score_late_four, reference_four)

@dataclass(frozen=True)
class DualLateFour:
    reference: object
    first_seat: int

    def __post_init__(self):
        if self.first_seat not in (0,1):
            raise ValueError("first must be one of the two long seats")

    def __call__(self,hand,target,history,player,rng):
        first=LateFourSpecialist(self.reference,self.first_seat)
        old=first(hand,target,history,player,rng)
        if player!=1-self.first_seat or len(history)!=6 or len(hand)!=2:
            return old
        if hand[0]==hand[1]:return old
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return old
        a,b,total=score_late_four(first,hand,history,player)
        if total<=0:
            raise AssertionError("nested FOUR true physical posterior empty")
        if hand[0]==old and b>a:return hand[1]
        if hand[1]==old and a>b:return hand[0]
        return old

def cohort(start,n,audit=30):
    if n<2:raise ValueError("need paired deals")
    base=reference_four()
    arms={"NeutralCutFour":base,
          "solo0":LateFourSpecialist(base,0),
          "solo1":LateFourSpecialist(base,1),
          "dual0first":DualLateFour(base,0),
          "dual1first":DualLateFour(base,1)}
    outcomes={k:bytearray(n) for k in arms}
    changed=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        physical=deal(4,Random(seed))
        traces={}
        for name,policy in arms.items():
            win,h=play(physical,policy,Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
            outcomes[name][i]=win
            traces[name]=h
            if i<audit:
                assert (independent_replay(physical,h)>10)==win,(name,seed)
                assert all(tuple(p for p,_ in moves)==tuple(range(4))
                           if round_no<7 else
                           tuple(p for p,_ in moves)==(0,1)
                           for round_no,(_,moves,_) in enumerate(h))
        for first in (0,1):
            name="dual"+str(first)+"first"
            prior="solo"+str(first)
            assert traces[name][:6]==traces[prior][:6],(seed,name)
            if traces[name]!=traces[prior]:
                changed[name]+=1
            for ref in (prior,"NeutralCutFour"):
                if outcomes[name][i] and not outcomes[ref][i]:
                    witnesses.setdefault((name,ref,"rescue"),seed)
                if outcomes[ref][i] and not outcomes[name][i]:
                    witnesses.setdefault((name,ref,"regression"),seed)
    print("DUAL_LATE_FOUR",start,n,"wins",
          {name:sum(v) for name,v in outcomes.items()},
          "changes",dict(changed),"witnesses",witnesses,flush=True)
    for first in (0,1):
        name="dual"+str(first)+"first"
        for ref in ("solo"+str(first),"NeutralCutFour"):
            r,l,d,h=paired(outcomes[name],outcomes[ref])
            print("DUAL_LATE_FOUR_PAIRED",start,n,name,"versus",ref,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return outcomes

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=30)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
