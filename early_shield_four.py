"""Exploratory early distant-last-copy protection for FOUR STANDARD.

A one-card reveal of the third copy of v >= target + active_seats can never
count v in the simultaneous round, so it makes the incumbent's path lose.
Intercept those *provably fatal* decisions even BEFORE the penultimate round
and substitute a pre-agreed own-hand alternative.

This is a guarded experiment: earlier deviations can invalidate the old
inverse-choice rank decoder's soundness. This file does NOT assert the old
decoder remains truthful after changed actions, and quantifies violations
from a PHYSICAL AUDITOR outside the playable policy. Do not promote before
that epistemic limitation is resolved.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from selective_prefetch_standard import arms as source_arms
from last_copy_shield_standard import LastCopyShield, paired


@dataclass(frozen=True)
class EarlyShieldFour:
    base: object
    ordering: str = "obsolete"
    only_viable: bool = True

    def __call__(self,hand,target,history,player,rng):
        normal=self.base(hand,target,history,player,rng)
        # The distribution is always 8,8,7,7 for 4 STANDARD seats.
        active=sum(int(len(history)<(8 if p<2 else 7)) for p in range(4))
        if active==0 or len(set(hand))<2:
            return normal
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if (shown[normal]!=2 or normal<target+active or
             (self.only_viable and any(shown[v]==3 for v in range(target,11)))):
            return normal
        alternatives=sorted(set(hand)-{normal})
        # Any replacement is pointwise non-regressive, regardless of the
        # quality of this ordering, because the original move is fatal.
        if self.ordering=="obsolete":
            return min(alternatives,key=lambda v:(v>=target,shown[v]==2,v))
        if self.ordering=="frontier":
            return min(alternatives,key=lambda v:(v<target,shown[v]==2,abs(v-target),v))
        if self.ordering=="highest":
            return max(alternatives)
        if self.ordering=="safe":
            return min(alternatives,key=lambda v:(shown[v]==2 and v>=target+active,
                                                  v<target,abs(v-target),v))
        raise ValueError(self.ordering)


def cohort(start,count,audit=64):
    base=source_arms(4)["atleast1"]
    policies={
        "incumbent":base,
        "late_shield":LastCopyShield(4,base),
        **{name:EarlyShieldFour(base,name) for name in
           ("obsolete","frontier","highest","safe")}
    }
    results={name:bytearray(count) for name in policies}
    witnesses={}
    changed=Counter()
    first_unsafe={}
    for k in range(count):
        seed=start+k
        hands=deal(4,Random(seed))
        ref=None
        for name,p in policies.items():
            win,trace=play(hands,p,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            results[name][k]=win
            if name=="incumbent":
                ref=trace
            elif trace!=ref:
                changed[name]+=1
                prior=0
                for ra,rb in zip(ref,trace):
                    if ra!=rb:break
                    prior+=1
                assert prior<len(trace) and prior<len(ref),(name,seed)
                before,moves,_=ref[prior]
                altered=dict(trace[prior][1])
                spent=Counter(v for _,mv,_ in ref[:prior] for _,v in mv)
                alive=len(moves)
                for seat,v in moves:
                    if altered[seat]!=v:
                        assert spent[v]==2 and v>=before+alive,(name,seed,prior,seat,v)
                if k<audit and name not in ("late_shield",):
                    # The old inverse-choice decoder may cease to be sound
                    # once a shielding action modifies the earlier transcript.
                    rem=[list(h) for h in hands]
                    for rnd,(_t,mv,_after) in enumerate(trace):
                        for seat,val in mv:rem[seat].remove(val)
                        deductions=base.base.baseline.public_absences(trace[:rnd+1])
                        errors=sum(bool(set(h)&deductions[seat])
                                   for seat,h in enumerate(rem))
                        if errors:
                            first_unsafe.setdefault(name,(seed,rnd,errors))
                            break
            assert not (results["incumbent"][k] and not win),(name,seed)
            if win!=results["incumbent"][k] and name!="incumbent":
                witnesses.setdefault((name,"rescue" if win else "regression"),seed)
            if k<audit:
                assert (independent_replay(hands,trace)>10)==win
    print("EARLY_SHIELD_FOUR",start,count,"incumbent",sum(results["incumbent"]),
          "first_unsound_inference",first_unsafe,flush=True)
    for name in policies:
        if name=="incumbent":continue
        r,l,d,h=paired(results[name],results["incumbent"])
        print("EARLY_SHIELD_ARM",name,"wins",sum(results[name]),
              "rescues",r,"regressions",l,"delta_pp",round(d,5),
              "half95_pp",round(h,5),"changed",changed[name],
              "first_rescue",witnesses.get((name,"rescue")),flush=True)
    return results


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=64)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
