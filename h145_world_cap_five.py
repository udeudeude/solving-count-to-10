"""H145: test FIVE's public posterior world-cap as an information bottleneck.

FROZEN developmental comparison: 1000 vs confirmed 5000 vs 10000 worlds.
Every policy has the identical H141 LAST opening and own opening-correct posterior.
No opponent real hand enters any live decision; source engine alone owns deal.
"""
import argparse
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h141_selfconsistent_five import H141TrueOpeningFive,changed_five_plan
from h142_independent_five import exact_two_sided_p
from last_copy_shield_standard import paired
from standard_champions import champion_standard

CAPS={"low":1000,"champion":5000,"extended":10000}

def cohort(start,n,audit=8):
    if n<2 or not 0<=audit<=n:raise ValueError("FIVE paired n>=2 and valid audit")
    # Champion first: replay auditing of other arms compares with this trace.
    policies={
        "champion":champion_standard(5),
        "low":H141TrueOpeningFive("last",1000,2),
        "extended":H141TrueOpeningFive("last",10000,2),
    }
    assert policies["champion"]==H141TrueOpeningFive("last",5000,2)
    outcomes={name:bytearray(n) for name in policies}
    strata=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        physical=deal(5,Random(seed))
        histories={}
        for name,policy in policies.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            outcomes[name][i]=won
            histories[name]=trace
            if i<audit or (name!="champion" and trace!=histories["champion"]):
                assert (independent_replay(physical,trace)>10)==won,(seed,name)
                assert all(tuple(seat for seat,_ in moves)==tuple(range(5))
                           for _before,moves,_after in trace),(seed,name)
        prefix=histories["champion"][:4]
        assert all(trace[:4]==prefix for trace in histories.values())
        if len(prefix)==4 and prefix[-1][2]<=10:
            table5,mass5,info5=changed_five_plan(prefix,"last",5000,2)
            table10,mass10,info10=changed_five_plan(prefix,"last",10000,2)
            worlds=info10[0]
            assert worlds==info5[0]
            if worlds<=1000:
                bucket="le1000"
            elif worlds<=5000:
                bucket="1001_5000"
            elif worlds<=10000:
                bucket="5001_10000"
                assert table10 and not table5
                assert 0<=info10[1]<=info10[2]<=mass10
                strata["new_worlds"]+=worlds
                strata["new_mass_gain_fraction_sum"]+=(info10[2]-info10[1])/mass10
                strata["strict_exact_mass_improvement"]+=int(info10[2]>info10[1])
                witnesses.setdefault("first_eligible_expanded",seed)
            else:
                bucket="gt10000"
            strata[bucket]+=1
            if bucket!="5001_10000":
                assert histories["extended"]==histories["champion"],(
                    seed,"cap-only challenger changed outside newly eligible prefix")
            if bucket in ("le1000","gt10000"):
                assert histories["low"]==histories["champion"],(
                    seed,"unchanged cap tier diverged")
            if histories["extended"]!=histories["champion"]:
                strata["changed_trace_5001_10000"]+=1
                witnesses.setdefault("first_changed_trace",seed)
            if outcomes["extended"][i] and not outcomes["champion"][i]:
                strata["rescue_5001_10000"]+=1
                witnesses.setdefault("first_rescue",seed)
            if outcomes["champion"][i] and not outcomes["extended"][i]:
                strata["regression_5001_10000"]+=1
                witnesses.setdefault("first_regression",seed)
        else:
            assert histories["extended"]==histories["champion"]
            strata["early_resolved"]+=1
        if (i+1)%50==0:
            print("H145_PROGRESS",start,i+1,
                  {name:sum(v) for name,v in outcomes.items()},flush=True)
    print("H145_FIVE",start,n,"wins",
          {name:sum(v) for name,v in outcomes.items()},
          "strata",dict(strata),"witnesses",witnesses,flush=True)
    for name in ("low","extended"):
        r,l,d,h=paired(outcomes[name],outcomes["champion"])
        print("H145_PAIRED",start,n,name,"vs champion",
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),
              "exact_p",exact_two_sided_p(r,l),flush=True)
    return outcomes,strata

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=8)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
