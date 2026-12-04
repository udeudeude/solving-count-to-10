"""Sound but more conservative public inverse-choice inference with early shield.

Unlike the exploratory EarlyShieldFour, this variant DOES NOT assume an
ordinary high-card choice on any public round where a remote fatal singleton
could have been shielded. The warning is public-only; the shield might not
actually have activated. This loses potentially useful information, so it
DOES NOT inherit the pointwise no-regression guarantee against the old
champion (which uses a different decoder). Measure both rescues/regressions.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from prefetch_aware_standard import PrefetchAwareRankedClock
from rank_absence_standard import RankedPluralityRescue
from selective_prefetch_standard import SelectivePrefetch
from early_shield_four import EarlyShieldFour
from last_copy_shield_standard import paired, champion


@dataclass(frozen=True)
class EarlyShieldAwareClock(PrefetchAwareRankedClock):
    def public_absences(self, history):
        absent=[set() for _ in range(4)]
        shown=Counter()
        for r,(target,moves,_after) in enumerate(history):
            assigned={v:self.owner(v,target,r,absent)
                      for v in range(target,11)}
            updates=[set() for _ in range(4)]
            active=sum(int(r<(8 if p<2 else 7)) for p in range(4))
            may_shield=(r<=6 and any(shown[v]==2 and v>=target+active
                                     for v in range(target,11)) and
                         all(shown[v]<3 for v in range(target,11)))
            for seat,played in moves:
                # A shield might have replaced ANY assigned/otherwise chosen
                # high card with this publicly seen value. No inverse rank
                # inference is valid here without exhaustive conditioning.
                if may_shield:
                    continue
                if played==target+1 and shown[played]==2:
                    continue
                if played<target:
                    updates[seat].update(v for v,owner in assigned.items()
                                         if owner==seat)
                elif played>=target+self.horizon:
                    if assigned[played]==seat:
                        updates[seat].update(v for v,owner in assigned.items()
                                             if owner==seat and v<played)
                    else:
                        updates[seat].update(v for v,owner in assigned.items()
                                             if owner==seat)
            for seat in range(4):
                absent[seat].update(updates[seat])
            shown.update(v for _,v in moves)
        return absent


def strategy(name="obsolete"):
    clock=EarlyShieldAwareClock(4,step=-1,horizon=1,reroute="all")
    base=SelectivePrefetch(RankedPluralityRescue(baseline=clock),
                           frozenset((1,2,3)))
    return EarlyShieldFour(base,name)


def cohort(start,n,audit=150):
    base=champion(4)
    arms={"champion":base}
    arms.update({name:strategy(name) for name in
                 ("obsolete","frontier","highest","safe")})
    outcomes={name:bytearray(n) for name in arms}
    seen={}
    false_absences=Counter()
    first_unsound={}
    for i in range(n):
        seed=start+i
        hands=deal(4,Random(seed))
        for name,p in arms.items():
            win,trace=play(hands,p,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            outcomes[name][i]=win
            if name!="champion" and win!=outcomes["champion"][i]:
                seen.setdefault((name,"rescue" if win else "regression"),seed)
            if i<audit:
                assert (independent_replay(hands,trace)>10)==win
                if name=="champion":continue
                remaining=[list(h) for h in hands]
                for rnd,(_before,moves,_after) in enumerate(trace):
                    for seat,val in moves:
                        remaining[seat].remove(val)
                    absences=p.base.base.baseline.public_absences(trace[:rnd+1])
                    for seat,hand in enumerate(remaining):
                        conflict=set(hand)&absences[seat]
                        if conflict:
                            false_absences[name]+=1
                            first_unsound.setdefault(name,(seed,rnd,seat,conflict))
    print("SOUND_EARLY_FOUR",start,n,
          "champion_wins",sum(outcomes["champion"]),
          "false_absences",dict(false_absences),
          "unsound_witnesses",first_unsound,flush=True)
    for name in arms:
        if name=="champion":continue
        r,l,d,h=paired(outcomes[name],outcomes["champion"])
        print("SOUND_EARLY_ARM",name,"wins",sum(outcomes[name]),
              "rescues",r,"regressions",l,"delta_pp",round(d,5),
              "half95_pp",round(h,5),
              "witness_rescue",seen.get((name,"rescue")),
              "witness_regression",seen.get((name,"regression")),flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("count",type=int)
    a.add_argument("--audit",type=int,default=150)
    x=a.parse_args()
    cohort(x.start,x.count,x.audit)
