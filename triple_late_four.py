"""Third exact FOUR coordinate-ascent step in the tiny 12-world endgame.

The first long-seat specialist is optimized against NeutralCutFour; the
second is optimized against the fixed first; NOW the first re-optimizes
against the full fixed two-specialist policy. The first/second/third
roles are algorithm construction, NOT sequential card play: all cards
are selected simultaneously. Each policy sees only its own hand and
public attributed action history.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from late_four_specialist import LateFourSpecialist,score_late_four,reference_four
from dual_late_four import DualLateFour


@dataclass(frozen=True)
class TripleLateFour:
    reference:object
    first_seat:int

    def __post_init__(self):
        if self.first_seat not in (0,1):
            raise ValueError("FOUR late first seat must be 0 or 1")

    def __call__(self,hand,target,history,player,rng):
        dual=DualLateFour(self.reference,self.first_seat)
        old=dual(hand,target,history,player,rng)
        if player!=self.first_seat or len(history)!=6 or len(hand)!=2:
            return old
        if hand[0]==hand[1]:return old
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return old
        a,b,total=score_late_four(dual,hand,history,player)
        if total<=0:raise AssertionError("triple FOUR physical posterior empty")
        if hand[0]==old and b>a:return hand[1]
        if hand[1]==old and a>b:return hand[0]
        return old


def cohort(start,n,audit=20):
    if n<2:raise ValueError("need at least two paired deals")
    base=reference_four()
    arms={"NeutralCutFour":base,
          "solo1":LateFourSpecialist(base,1),
          "dual0first":DualLateFour(base,0),
          "dual1first":DualLateFour(base,1),
          "triple0first":TripleLateFour(base,0),
          "triple1first":TripleLateFour(base,1)}
    wins={name:bytearray(n) for name in arms}
    first={}
    changes=Counter()
    for i in range(n):
        seed=start+i
        hands=deal(4,Random(seed))
        traces={}
        for name,p in arms.items():
            w,h=play(hands,p,Random(seed+10_000_000),
                     trace=True,cards_per_turn=1)
            wins[name][i]=w
            traces[name]=h
            if i<audit:
                assert (independent_replay(hands,h)>10)==w,(seed,name)
                assert all(tuple(p for p,_ in moves)==tuple(range(4))
                           if r<7 else tuple(p for p,_ in moves)==(0,1)
                           for r,(_,moves,_) in enumerate(h))
        for role in (0,1):
            name="triple"+str(role)+"first"
            before="dual"+str(role)+"first"
            assert traces[name][:6]==traces[before][:6],(seed,name)
            if traces[name]!=traces[before]:
                changes[name]+=1
            for ref in (before,"solo1","NeutralCutFour"):
                if wins[name][i] and not wins[ref][i]:
                    first.setdefault((name,ref,"rescue"),seed)
                if wins[ref][i] and not wins[name][i]:
                    first.setdefault((name,ref,"regression"),seed)
    print("TRIPLE_LATE_FOUR",start,n,"wins",
          {name:sum(v) for name,v in wins.items()},
          "changes",dict(changes),"witnesses",first,flush=True)
    for role in (0,1):
        name="triple"+str(role)+"first"
        for ref in ("dual"+str(role)+"first","solo1","NeutralCutFour"):
            r,l,d,h=paired(wins[name],wins[ref])
            print("TRIPLE_LATE_FOUR_PAIRED",start,n,name,"versus",ref,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return wins


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("count",type=int)
    a.add_argument("--audit",type=int,default=20)
    x=a.parse_args()
    cohort(x.start,x.count,x.audit)
