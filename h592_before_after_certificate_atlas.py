"""H592: exact causal timing of H588's certified fatal-action interventions.

For all 27 previously archived *development* original 4/5/6 changed deals,
is the game already omnisciently impossible BEFORE the guard first changes a
card, or did that simultaneous altered row itself destroy the last chance?
This is retrospective full-hand mathematical diagnosis, never a legal policy.
"""
import json
from collections import Counter
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h588_self_occlusion_guard import (
    H588Guard, residual, first_change_certificate, public_spent
)
from h589_exact_private_failure_oracle import exact_suffix, independent_witness


def dead_needed(target, history):
    used=public_spent(history)
    return [r for r in range(target,11) if used[r]==3]


def inspect_one(players, seed, mode, expected_after):
    rounds={4:7,5:6,6:5}[players]
    initial=deal(players,Random(seed))
    champion_won, champion=play(initial,champion_standard(players),
                                 Random(seed+10_000_000),trace=True)
    guard=H588Guard(players,mode)
    corrected_won,history=play(initial,guard,
                                 Random(seed+10_000_000),trace=True)
    assert not champion_won and not corrected_won
    idx,changes=first_change_certificate(initial,champion,history)
    assert idx is not None and changes
    pre=history[:idx]
    post=history[:idx+1]
    before_t=history[idx][0]
    after_t=history[idx][2]
    pre_dead=dead_needed(before_t,pre)
    post_dead=dead_needed(after_t,post)
    before_rows=exact_suffix(residual(initial,pre),before_t,rounds-idx)
    after_rows=exact_suffix(residual(initial,post),after_t,rounds-idx-1)
    before_possible=before_rows is not None
    after_possible=after_rows is not None
    assert after_possible==expected_after,("H589 frozen source disagreement",players,seed,mode)
    if before_possible:
        independent_witness(initial,pre,before_rows)
    if after_possible:
        independent_witness(initial,post,after_rows)
    result=dict(players=players,seed=seed,mode=mode,first_changed_round=idx+1,
        target_before=before_t,target_after=after_t,
        dead_needed_before=pre_dead,dead_needed_after=post_dead,
        pre_row_omniscient_win_exists=before_possible,
        post_row_omniscient_win_exists=after_possible,
        action_row_destroyed_last_win=before_possible and not after_possible,
        already_impossible_before_action=not before_possible,
        deterministic_offsupport_fallbacks=guard.fallbacks,
        pre_row_winning_schedule=before_rows if before_possible else None)
    print("H592_CASE "+json.dumps(result,sort_keys=True),flush=True)
    return result


def run():
    with open("H589_CAPTURED_EXACT_RESIDUAL_ATLAS.json",encoding="utf-8") as f:
        archive=json.load(f)
    assert archive["status"]=="independent_all_four_workflow_jobs_success"
    source_cases={(cohort["players"],c["seed"],c["mode"]):c
                  for cohort in archive["cohorts"] for c in cohort["cases"]}
    assert len(source_cases)==54
    all_cases=[]
    for (players,seed,mode),old in sorted(source_cases.items()):
        all_cases.append(inspect_one(players,seed,mode,old["open_hand_suffix_exists"]))
    by_count={}
    for p in (4,5,6):
        records=[r for r in all_cases if r["players"]==p and r["mode"]=="bridge"]
        by_count[str(p)]={"distinct_changed_deals":len(records),
            "already_dead_needed_rank_before":sum(bool(r["dead_needed_before"]) for r in records),
            "omniscient_win_possible_before":sum(r["pre_row_omniscient_win_exists"] for r in records),
            "omniscient_win_possible_after":sum(r["post_row_omniscient_win_exists"] for r in records),
            "newly_destroyed_at_first_guard_row":sum(r["action_row_destroyed_last_win"] for r in records),
            "already_impossible_before_guard":sum(r["already_impossible_before_action"] for r in records),
            "off_support_fallbacks_bridge_total":sum(r["deterministic_offsupport_fallbacks"] for r in records)}
    print("H592_SUMMARY "+json.dumps({"counts":by_count,"cases":all_cases},sort_keys=True),flush=True)
    return by_count

if __name__=="__main__":
    run()
