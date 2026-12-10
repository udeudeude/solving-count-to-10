"""H385: unchanged H384 strategy on new 1500+1500 physical FOUR DEVELOPMENT deals.

H384's exact original-30-card posterior is imported unmodified.
These seeds are NOT virgin championship confirmation holdouts.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h384_early_slot_coherent_four import H384CoherentFour, h384_plan, residual
from h382_rank_slot_certificate_standard import saturated_forced
from standard_champions import champion_standard, pre_h395_four

STARTS=(20402500000,20402520000)
GAMES=1500


def compare(a,b):
    if len(a)!=len(b) or len(a)<2:
        raise ValueError("paired source arrays required")
    resc=sum(x and not y for x,y in zip(a,b))
    reg=sum(y and not x for x,y in zip(a,b))
    n=len(a)
    delta=(resc-reg)/n
    var=((resc+reg)/n-delta**2)*n/(n-1)
    count=resc+reg
    p=min(1.,2*sum(comb(count,j) for j in range(min(resc,reg)+1))/2**count) if count else 1.
    return dict(rescues=resc,regressions=reg,delta_pp=100*delta,
        approx_half95_pp=196*max(0.,var/n)**.5,exact_p_two_sided=p)


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("registered new development seeds required")
    policies={"H262":pre_h395_four(),
              "H384_bayes":H384CoherentFour("bayes"),
              "H384_min_ablation":H384CoherentFour("min")}
    flags={name:bytearray(games) for name in policies}
    changes=Counter()
    first={}
    for i in range(games):
        seed=start+i
        original=deal(4,Random(seed))
        assert tuple(map(len,original))==(8,8,7,7)
        assert Counter(v for h in original for v in h)==Counter({
            v:3 for v in range(1,11)})
        histories={}
        for name,policy in policies.items():
            won,trace=play(original,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            flags[name][i]=int(won)
            histories[name]=trace
            if i<audit:
                assert (independent_replay(original,trace)>10)==won
            if not won:
                assert len(trace)==7
            assert all(tuple(s for s,_v in moves)==(0,1,2,3)
                       for _t,moves,_u in trace)
        old,new=histories["H262"],histories["H384_bayes"]
        assert old[:min(len(old),5)]==new[:min(len(new),5)]
        cut_changed=(old[:6]!=new[:6])
        changes["changed_first_six"]+=int(cut_changed)
        if cut_changed:
            assert not flags["H262"][i],("certified early slot changes winner",seed)
            before=old[5][0]
            pfx=old[:5]
            rem=residual(original,pfx)
            for seat,old_val in old[5][1]:
                changed=dict(new[5][1])[seat]
                if old_val!=changed:
                    certificate=saturated_forced(rem[seat],before,pfx,4)
                    assert certificate==changed
                    changes["certified_early_actions"]+=1
            first.setdefault("first_early_change",seed)
        if len(new)>=6 and new[5][2]<=10:
            rem=residual(original,new[:6])
            table,info=h384_plan(tuple(new[:6]))
            assert info[0]>0 and info[1]>0 and 0<=info[2]<=info[1]
            for s in (0,1):
                assert rem[s] in table[s]
            changes["posterior_supported_games"]+=1
        if flags["H384_bayes"][i] and not flags["H262"][i]:
            first.setdefault("bayes_rescue",seed)
            changes["rescues_changed_first_six" if cut_changed else "rescues_same_first_six"]+=1
        if flags["H262"][i] and not flags["H384_bayes"][i]:
            first.setdefault("bayes_regression",seed)
            changes["regressions_changed_first_six" if cut_changed else "regressions_same_first_six"]+=1
        if (i+1)%250==0:
            print("H385_PROGRESS",start,i+1,flush=True)
    return dict(experiment="H385",start=start,players=4,games=games,
         qualified={"wins":sum(flags["H262"]),
                     "flags_hex":bytes(flags["H262"]).hex()},
         policies={name:{"wins":sum(flags[name]),
                "flags_hex":bytes(flags[name]).hex(),
                "paired_vs_H262":compare(flags[name],flags["H262"])}
             for name in ("H384_bayes","H384_min_ablation")},
         mechanism=dict(changes),first_witnesses=first,
         all_original_physical_replays=(audit==games),
         caveat="FROZEN new 2x1500 development seeds; not virgin championship holdout or champion promotion")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    ap.add_argument("--audit",type=int,default=GAMES)
    a=ap.parse_args()
    out=cohort(a.start,a.games,a.audit)
    print("H385_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
