"""H616 selected retrospective FIVE original-game physical counterexamples.

Seeds were explicitly chosen *after* viewing frozen H614 flags. They do NOT
create prospective evidence and NEVER feed opponent hands to live decisions.
"""
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h611_weighted_holder_atlas import (
    CAP, STARTS, LearnedTurnstile, masks_from_train, observe,
)
from h614_pooled_obsolete_original import ObsoleteOnlyGlobal

SEEDS=(20614050014,20614050198,20614150018,
       20614150123,20614150166,20614150195)


def needed_extinct(history, row_index):
    played=Counter(card for _before, row, _after in history[:row_index+1]
                   for seat, card in row)
    target=history[row_index][2]
    return [rank for rank in range(target,11) if played[rank]>=3]


def study():
    n=5
    tr, _, _=observe(n,STARTS[n][0],200)
    global_mask, source_masks=masks_from_train(n,tr)
    out=[]
    for seed in SEEDS:
        original=deal(n,Random(seed))
        policies={
            "champion":champion_standard(n),
            "source":LearnedTurnstile(n,source_masks),
            "global":LearnedTurnstile(n,(global_mask,)*n),
            "obsolete_only":ObsoleteOnlyGlobal(n,global_mask),
        }
        statuses={}
        for name,policy in policies.items():
            won,history=play(original,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            assert (independent_replay(original,history)>10)==won
            assert len(history)<=CAP[n] and (won or len(history)==CAP[n])
            statuses[name]=(bool(won),history)
        for name,(won,hist) in statuses.items():
            assert hist[:CAP[n]-2]==statuses["champion"][1][:CAP[n]-2]
        index=CAP[n]-2
        assert all(len(hist)>index for won,hist in statuses.values())
        row={
            name:{
                "wins":won,
                "before":hist[index][0],
                "plays":[v for s,v in hist[index][1]],
                "after":hist[index][2],
                "needed_rank_exhaustion":needed_extinct(hist,index),
                "final_play":(
                    [v for s,v in hist[index+1][1]]
                    if len(hist)>index+1 else None),
            }
            for name,(won,hist) in statuses.items()
        }
        champion=row["champion"]
        changes={k:[
            {"seat":seat,"champion":champion["plays"][seat],
             "challenger":val}
            for seat,val in enumerate(v["plays"])
            if val!=champion["plays"][seat]]
            for k,v in row.items() if k!="champion"}
        out.append({"seed":seed,"physically_independent_replay":True,
                    "public_penultimate":row,"changed_seats":changes})
    result={
        "experiment":"H616 selected retrospective original FIVE witness audit",
        "source":"Frozen H614 flags (selection AFTER outcome inspection)",
        "global_mask":global_mask,"source_masks":source_masks,
        "cases":out,
        "limitations":"Selected original physical deals, NO new win-rate estimate and no hidden-hand live leak."}
    print("H616_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    study()
