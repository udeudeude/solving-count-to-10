"""H161: SIX H155 failure anatomy, paired original deals and exact offline oracle.

The acting strategies receive only own private hand and public attributable
history. Exact omniscient residual-hand feasibility is computed solely AFTER
the opening by the external evaluator, never fed into player choices.
"""
import argparse
from collections import Counter
from math import comb,sqrt
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only,fatal_public_rank
from h122_physical_posterior_six import CorrectedTeamSix
from h155_reserve_six import H155ReserveSix

POLICIES={
    "H126":CorrectedTeamSix(10000,False,2),
    "H155":H155ReserveSix("reserve_pair_crowded",10000,2),
}

def exact_paired_p(rescues,regressions):
    n=rescues+regressions
    if not n:return 1.
    # Recursive exact binomial left-tail mass (n <= the bounded cohort count).
    x=2.**(-n)
    s=x
    for k in range(1,min(rescues,regressions)+1):
        x*= (n-k+1)/k
        s+=x
    return min(1.,2*s)

def inspect_deal(seed,audit=False):
    physical=deal(6,Random(seed))
    assert tuple(map(len,physical))==(5,)*6
    findings={}
    for name,policy in POLICIES.items():
        target,prefix,residual=opening_only(physical,6,policy)
        feasible=omniscient_two_rounds(target,residual)
        dead=fatal_public_rank(target,prefix)
        won,trace=play(physical,policy,Random(seed+10000000),
                       cards_per_turn=1,trace=True)
        assert trace[:len(prefix)]==prefix, (seed,name,"source opening")
        assert not won or feasible, (seed,name,"oracle upper bound")
        assert not dead or not feasible, (seed,name,"missing needed rank")
        if audit:
            assert (independent_replay(physical,trace)>10)==won,(seed,name)
            assert all(tuple(p for p,_v in moves)==tuple(
                p for p,h in enumerate(physical) if len(h)>r)
                for r,(_before,moves,_after) in enumerate(trace)), (seed,name)
        findings[name]={"win":bool(won),"feasible":bool(feasible),
                        "recoverable_loss":bool(feasible and not won),
                        "dead":bool(dead),"early_win":target>10,
                        "target":target}
    return findings

def cohort(start,n,audit=24):
    if n<2 or not 0<=audit<=n or n>1020:
        raise ValueError("valid independent development cohorts only")
    c=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        z=inspect_deal(seed,i<audit)
        old,new=z["H126"],z["H155"]
        for name,p in z.items():
            for field in ("win","feasible","recoverable_loss","dead","early_win"):
                c[name+"_"+field]+=int(p[field])
            c[name+"_target_sum"]+=p["target"]
            if p["recoverable_loss"]:
                witnesses.setdefault(name+"_recoverable_loss",seed)
        for field in ("win","feasible"):
            if new[field] and not old[field]:
                c[field+"_rescue"]+=1
                witnesses.setdefault(field+"_rescue",seed)
            if old[field] and not new[field]:
                c[field+"_regression"]+=1
                witnesses.setdefault(field+"_regression",seed)
        pair=(int(old["feasible"]),int(new["feasible"]))
        c["oracle_pair_"+str(pair)]+=1
        if old["feasible"] and new["feasible"] and old["win"]!=new["win"]:
            c["both_feasible_win_delta"]+=int(new["win"])-int(old["win"])
            witnesses.setdefault("both_feasible_discordance",seed)
        if (i+1)%100==0:
            print("H161_PROGRESS",start,i+1,"wins",
                  c["H126_win"],c["H155_win"],
                  "oracle",c["H126_feasible"],c["H155_feasible"],flush=True)
    # Exact algebra: actual victories = physically feasible - feasible-but-lost.
    for name in POLICIES:
        assert c[name+"_win"]==c[name+"_feasible"]-c[name+"_recoverable_loss"]
        assert c[name+"_dead"]<=n-c[name+"_feasible"]
    expected_delta=(c["H155_feasible"]-c["H126_feasible"]) - (
        c["H155_recoverable_loss"]-c["H126_recoverable_loss"])
    assert c["H155_win"]-c["H126_win"]==expected_delta
    assert sum(v for k,v in c.items() if k.startswith("oracle_pair_"))==n
    for label in ("win","feasible"):
        r,l=c[label+"_rescue"],c[label+"_regression"]
        d=(r-l)/n
        var=((r+l)/n-d*d)*n/(n-1)
        c[label+"_delta_pp"]=round(100*d,5)
        c[label+"_half95_pp"]=round(196*sqrt(var/n),5)
        c[label+"_exact_p"]=exact_paired_p(r,l)
    print("H161_SIX",start,n,dict(c),"witnesses",witnesses,flush=True)
    return c

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=24)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
