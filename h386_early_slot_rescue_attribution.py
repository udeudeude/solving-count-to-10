"""H386: reproduce H384 FOUR rescues and identify ACTUAL first divergence.

Offline original dealt hands only used for verification. Both acting H262 and
H384 policies are unchanged; all 600 seeds historical development only.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h384_early_slot_coherent_four import H384CoherentFour
from standard_champions import champion_standard, pre_h395_four

STARTS=(20402400000,20402410000)


def cohort(start,games=300):
    if start not in STARTS or not 2<=games<=300:
        raise ValueError("registered prior H384 development blocks only")
    control=pre_h395_four()
    candidate=H384CoherentFour("bayes")
    stats=Counter()
    examples={}
    flags={k:bytearray(games) for k in (
        "H262","H384","different_first_six","rescue_changed_first_six",
        "rescue_same_first_six","regression_changed_first_six",
        "regression_same_first_six","different_final_on_same_prefix")}
    for i in range(games):
        seed=start+i
        hands=deal(4,Random(seed))
        wa,old=play(hands,control,Random(seed+10000000),
                    trace=True,cards_per_turn=1)
        wb,new=play(hands,candidate,Random(seed+10000000),
                    trace=True,cards_per_turn=1)
        assert (independent_replay(hands,old)>10)==wa
        assert (independent_replay(hands,new)>10)==wb
        assert old[:5]==new[:5] and len(old)<=7 and len(new)<=7
        if not wa:
            assert len(old)==7
        if not wb:
            assert len(new)==7
        changed=old[:6]!=new[:6]
        flags["H262"][i]=int(wa)
        flags["H384"][i]=int(wb)
        flags["different_first_six"][i]=int(changed)
        stats["different_first_six"]+=int(changed)
        if not changed and old!=new:
            flags["different_final_on_same_prefix"][i]=1
            stats["different_final_on_same_prefix"]+=1
        if wb and not wa:
            typ="rescue_changed_first_six" if changed else "rescue_same_first_six"
            stats[typ]+=1
            flags[typ][i]=1
            examples.setdefault(typ,dict(seed=seed,old=old,new=new))
        if wa and not wb:
            typ="regression_changed_first_six" if changed else "regression_same_first_six"
            stats[typ]+=1
            flags[typ][i]=1
            examples.setdefault(typ,dict(seed=seed,old=old,new=new))
        stats["H262_wins"]+=int(wa)
        stats["H384_wins"]+=int(wb)
    result=dict(experiment="H386",players=4,start=start,games=games,
        stats=dict(sorted(stats.items())),
        binary_flags_hex={k:bytes(v).hex() for k,v in flags.items()},
        original_examples=examples,
        original_source_replayed=True,
        caveat="Retrospective causal-attribution diagnosis of already used H384 development deals; not promotion or new holdout")
    print("H386_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    a=p.parse_args()
    cohort(a.start,a.games)
