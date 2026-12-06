"""H147: diagnose actual >5000-world FIVE public prefixes.

Uses only PUBLIC opening history to select diagnostic seeds. Full physical
original hands enter only the simulator, never a policy's information set.
The known H146 census seeds are DEVELOPMENT diagnostics, NOT independent
untouched confirmatory holdouts.
"""
import argparse
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h139_coherent_collision_standard import CoherentCollisionStandard
from h141_selfconsistent_five import H141TrueOpeningFive,changed_five_plan
from h146_public_world_census_five import public_world_count_five


def cohort(start,n,audit=8):
    if n<2 or not 0<=audit<=n:
        raise ValueError("n>=2 and valid audit")
    baseline=CoherentCollisionStandard(5,"last")
    cap5=H141TrueOpeningFive("last",5000,2)
    cap10=H141TrueOpeningFive("last",10000,2)
    counts=Counter()
    discovered=[]
    for i in range(n):
        seed=start+i
        hands=deal(5,Random(seed))
        _won,history=play(hands,baseline,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
        if len(history)<4:continue
        prefix=history[:4]
        worlds,category=public_world_count_five(prefix)
        if not 5000<worlds<=10000:continue
        counts["newly_eligible"]+=1
        tables,mass,(nworlds,before,after,flips)=changed_five_plan(
            prefix,"last",10000,2)
        assert tables and nworlds==worlds
        assert mass>0 and 0<=before<=after<=mass
        assert flips>=0
        oldwin,oldtrace=play(hands,cap5,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
        newwin,newtrace=play(hands,cap10,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
        assert oldtrace[:4]==newtrace[:4]==prefix
        assert (independent_replay(hands,oldtrace)>10)==oldwin
        assert (independent_replay(hands,newtrace)>10)==newwin
        assert all(tuple(s for s,_v in moves)==tuple(range(5))
                   for _target,moves,_after in oldtrace+newtrace)
        counts["strict_gain"]+=int(after>before)
        counts["changed_trace"]+=int(oldtrace!=newtrace)
        counts["rescues"]+=int(newwin and not oldwin)
        counts["regressions"]+=int(oldwin and not newwin)
        discovered.append((seed,worlds,mass,before,after,flips,
                           oldwin,newwin,oldtrace!=newtrace))
        print("H147_CAP_WITNESS",seed,"worlds",worlds,"mass",mass,
              "before",before,"after",after,"flips",flips,
              "conditional_gain_pp",round(100*(after-before)/mass,8),
              "cap5_win",oldwin,"cap10_win",newwin,
              "changed",oldtrace!=newtrace,flush=True)
    print("H147_SUMMARY",start,n,"totals",dict(counts),
          "witness_count",len(discovered),flush=True)
    return counts,discovered


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=8)
    args=parser.parse_args()
    cohort(args.start,args.count,args.audit)
