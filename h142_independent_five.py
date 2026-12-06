"""H142 FROZEN prospective FIVE STANDARD H141 versus H127 holdout.

No new strategy changes are permitted after freezing this comparison.
H141 last-copy opening + properly conditioned 5000-world two-pass posterior
was selected on 400 separate development deals only.
"""
import argparse
from math import comb,sqrt
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h141_selfconsistent_five import H141TrueOpeningFive
from standard_champions import champion_standard


def exact_two_sided_p(rescues,regressions):
    n=rescues+regressions
    if not n:return 1.0
    lo=min(rescues,regressions)
    return min(1.0,2*sum(comb(n,k) for k in range(lo+1))/2**n)


def cohort(start,n,audit=40):
    if n<2 or not 0<=audit<=n:raise ValueError("frozen count and audit valid")
    control=champion_standard(5)
    candidate=H141TrueOpeningFive("last",5000,2)
    old=new=rescues=regressions=changed=0
    witnesses={}
    for i in range(n):
        seed=start+i
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,6,6,6,6)
        a,original=play(physical,control,Random(seed+10000000),
                        trace=True,cards_per_turn=1)
        b,proposed=play(physical,candidate,Random(seed+10000000),
                        trace=True,cards_per_turn=1)
        old+=int(a);new+=int(b)
        changed+=int(original!=proposed)
        if b and not a:
            rescues+=1;witnesses.setdefault("first_rescue",seed)
        if a and not b:
            regressions+=1;witnesses.setdefault("first_regression",seed)
        if original!=proposed:
            witnesses.setdefault("first_changed_trace",seed)
        if i<audit or original!=proposed:
            for policy_name,won,trace in (
                    ("h127",a,original),("h141_last",b,proposed)):
                assert (independent_replay(physical,trace)>10)==won,(
                    seed,policy_name,"source replay")
                for r,(_before,moves,_after) in enumerate(trace):
                    assert tuple(seat for seat,_rank in moves)==(
                        0,1,2,3,4),(seed,policy_name,r)
        if (i+1)%250==0:
            print("H142_PROGRESS",start,i+1,
                  "h127",old,"h141_last",new,flush=True)
    assert new-old==rescues-regressions
    delta=(rescues-regressions)/n
    variance=((rescues+regressions)/n-delta**2)*n/(n-1)
    print("H142_HOLDOUT",start,n,
          "h127_wins",old,"h141_last_wins",new,
          "rescues",rescues,"regressions",regressions,
          "delta_pp",round(100*delta,6),
          "half95_pp",round(196*sqrt(variance/n),6),
          "paired_exact_p",round(exact_two_sided_p(rescues,regressions),12),
          "changed_traces",changed,"witnesses",witnesses,flush=True)
    return old,new,rescues,regressions


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=40)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
