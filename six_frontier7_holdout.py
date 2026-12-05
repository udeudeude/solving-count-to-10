"""Prospectively FROZEN independent holdout of public-frontier SIX nominee.

Selected once from two 450-deal DEVELOPMENT cohorts at starts 496600000
and 497600000. The single PREDECLARED challenger chooses the lower spare
seat while the publicly counted target is below 7, otherwise the higher
spare seat. No tuning on this holdout. It competes against the confirmed
advanced shield and against the fixed high spare; fixed low is a control.

No one sees another player's private hand. All four policies retain the
identical first-three-round opening, public attribution, one-card per turn,
and correct original-shield-conditioned posterior for local choices.
"""
from collections import Counter
from random import Random
import argparse

from game import deal,play
from policy_conditioned_posterior import actual_shield,PolicyConditionedPosterior
from conditioned_spare_six import ConditionedSpareSix,spare_seats
from dynamic_spare_six import DynamicSpareSix,public_role
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


def cohort(start,count,audit=30):
    if count<2:raise ValueError("paired independent sample required")
    ref=actual_shield(6)
    arms={"shield":ref,
          "high":ConditionedSpareSix(ref,"high"),
          "low":ConditionedSpareSix(ref,"low"),
          "frontier7":DynamicSpareSix(ref,"frontier7")}
    out={name:bytearray(count) for name in arms}
    gates=Counter()
    changed=Counter()
    first={}
    for i in range(count):
        seed=start+i
        physical=deal(6,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,h=play(physical,policy,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
            out[name][i]=won
            traces[name]=h
            if i<audit:
                assert (independent_replay(physical,h)>10)==won,(name,seed)
                assert all(tuple(p for p,_ in moves)==tuple(range(6))
                           for _t,moves,_next in h),(name,seed)
        prior=traces["shield"]
        if len(prior)<=3:continue
        history=prior[:3]
        assert all(h[:3]==history for h in traces.values()),seed
        role=public_role(history,"frontier7")
        gates[role]+=1
        changed["frontier_vs_shield"]+=traces["frontier7"]!=prior
        if i<audit:
            rem=[list(h) for h in physical]
            for _t,moves,_after in history:
                for p,v in moves:rem[p].remove(v)
            nominated=spare_seats(history)[int(role=="high")]
            exact=PolicyConditionedPosterior(
                6,ref,rem[nominated],history,nominated)
            assert exact.supports(rem),(seed,"actual physical world excluded")
        for name in ("frontier7","high","low"):
            for baseline in ("shield","high"):
                if name==baseline:continue
                if out[name][i] and not out[baseline][i]:
                    first.setdefault((name,baseline,"rescue"),seed)
                if out[baseline][i] and not out[name][i]:
                    first.setdefault((name,baseline,"regression"),seed)
    print("SIX_FRONTIER7_HOLDOUT",start,count,
          "wins",{n:sum(v) for n,v in out.items()},
          "public_nomination",dict(gates),
          "changes",dict(changed),
          "first",{str(k):v for k,v in first.items()},flush=True)
    for name in ("frontier7","high","low"):
        for base in ("shield","high"):
            if name==base:continue
            r,l,d,h=paired(out[name],out[base])
            print("SIX_FRONTIER7_PAIRED",start,count,name,"versus",base,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=30)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
