"""Independent frozen actual-play confirmation for the six-player meta selector.

Read-only predefined cohorts: 96000000..96005999 and 96100000..96105999.
NOT used for training, screening, or changing MODE membership. Runs an
independent paired deal for ThirdSix, JointThreeSix, and the public-state
exact-payoff selector; includes exact conditional expectation as a variance-
reduced audit and independent compulsory one-card replay on sampled deals.
"""
from math import sqrt
from random import Random
import sys

from game import deal,play
from third_six import ThirdSix
from joint_three_six import JointThreeSix
from public_meta_team_six import BestPublicNominationSix,best_public_nomination
from final_round_reservation import independent_replay
from dynamic_role_team_six import paired


def confirm(start,n):
    if start not in (96000000,96100000) or n != 6000:
        raise ValueError("use a reserved untouched cohort of exactly 6000")
    policies={
        "incumbent_third":ThirdSix(),
        "fixed_joint":JointThreeSix(),
        "meta_public":BestPublicNominationSix(),
    }
    results={k:bytearray(n) for k in policies}
    expected_third=[]
    expected_fixed=[]
    selected={}
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        old,history=play(hands,policies["incumbent_third"],
                         Random(seed+10_000_000),trace=True,cards_per_turn=1)
        results["incumbent_third"][i]=old
        if i<40:
            assert (independent_replay(hands,history)>10)==old
        for name in ("fixed_joint","meta_public"):
            if i<40:
                won,trace=play(hands,policies[name],Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
                assert trace[:3]==history[:3]
                assert (independent_replay(hands,trace)>10)==won
                assert all(len(moves)==6 for _,moves,_ in trace)
            else:
                won=play(hands,policies[name],Random(seed+10_000_000),
                         cards_per_turn=1)
            results[name][i]=won
        if len(history)>=3 and history[2][2]<=10:
            mode,seats,_,diag=best_public_nomination(history[:3])
            best,mass,fixed,third,_=diag
            if mass:
                expected_third.append((best-third)/mass)
                expected_fixed.append((best-fixed)/mass)
                selected[mode]=selected.get(mode,0)+1
            else:
                expected_third.append(0.)
                expected_fixed.append(0.)
        else:
            expected_third.append(0.)
            expected_fixed.append(0.)
        if results["meta_public"][i]!=old:
            tag="rescue" if results["meta_public"][i] else "regression"
            witnesses.setdefault(tag,seed)
    for name,cohort in results.items():
        resc,reg,d,h=paired(cohort,results["incumbent_third"])
        print("META_FROZEN_ACTUAL",start,n,name,
              "wins",sum(cohort),"third_wins",sum(results["incumbent_third"]),
              "rescues",resc,"regressions",reg,"delta_pp",round(d,5),
              "95half_pp",round(h,5),"witnesses",witnesses,flush=True)
    for tag,samples in (("vs_third",expected_third),
                        ("vs_fixed",expected_fixed)):
        mean=sum(samples)/n
        var=sum((x-mean)**2 for x in samples)/(n-1)
        h=1.96*sqrt(var/n)
        print("META_FROZEN_EXACT",start,n,tag,
              "expected_gain_pp",round(mean*100,6),
              "95half_pp",round(h*100,6),
              "selection_counts",selected,flush=True)
    return results


if __name__=="__main__":
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 96000000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 6000
    confirm(seed,n)
