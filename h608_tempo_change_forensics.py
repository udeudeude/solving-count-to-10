"""H608: exact retrospective intervention forensics on frozen H607 data.

No use of perfect-information oracle during play: champion and H607 policies
are re-run with their legal own-hand/public-history arguments. The omniscient
offline analysis only inspects completed traces and forced physical last rows.
"""
import argparse
import json
from collections import Counter, defaultdict
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h607_singleton_tempo import CAP, STARTS, H607SingletonTempo


def advance(target, moves):
    counts=Counter(moves)
    while target<=10 and counts[target]==1:
        target+=1
    return target


def tail_forced(original, public_prefix, choices):
    """Independent literal physical replay of TWO remaining one-card rows.

    Only FIVE/SIX (two cards per seat), never the uneven FOUR suffix.
    Returns exact count and forced final row, or empty final if already won.
    """
    players=len(original)
    assert players in (5,6)
    remaining=[list(h) for h in original]
    target=1
    for before,row,after in public_prefix:
        assert before==target
        for seat,v in row:
            remaining[seat].remove(v)
        target=advance(target,[v for _s,v in row])
        assert target==after
    assert all(len(h)==2 for h in remaining)
    assert len(choices)==players
    for seat,v in enumerate(choices):
        remaining[seat].remove(v)
    mid=advance(target,choices)
    if mid>10:
        return True,mid,()
    final=tuple(h[0] for h in remaining)
    return advance(mid,final)>10,mid,final


def audit(players):
    with open("H607_CAPTURED_VERIFIED_LEGAL_TEMPO.json",encoding="utf-8") as f:
        source=json.load(f)
    assert source["all_seven_jobs_passed"]
    assert players in (4,5,6)
    blocks=sorted((x for x in source["source_blocks"]
                   if x["players"]==players),key=lambda x:x["start"])
    assert tuple(b["start"] for b in blocks)==STARTS[players]
    summary=defaultdict(Counter)
    intervention_records=[]
    pooled=Counter()
    for block in blocks:
        flags={k:bytes.fromhex(v) for k,v in block["flags_hex"].items()}
        assert all(len(v)==60 for v in flags.values())
        for idx in range(60):
            seed=block["start"]+idx
            original=deal(players,Random(seed))
            assert Counter(v for h in original for v in h)==Counter(
                {r:3 for r in range(1,11)})
            assert tuple(map(len,original))==(
                (8,8,7,7) if players==4 else (30//players,)*players)
            trajectories={}
            for name in ("champion","spend","reserve"):
                policy=(champion_standard(players) if name=="champion"
                        else H607SingletonTempo(players,name))
                won,trace=play(original,policy,Random(seed+10_000_000),
                               cards_per_turn=1,trace=True)
                assert (independent_replay(original,trace)>10)==won
                assert flags[name][idx]==int(won),(players,seed,name)
                assert len(trace)<=CAP[players]
                assert won or len(trace)==CAP[players]
                assert all(tuple(s for s,_ in row)==tuple(range(players))
                           for _,row,_ in trace)
                trajectories[name]=(won,trace)
            reference_won,reference_trace=trajectories["champion"]
            for mode in ("spend","reserve"):
                won,trace=trajectories[mode]
                assert reference_trace[:CAP[players]-2]==trace[:CAP[players]-2]
                if len(trace)<CAP[players]-1 or len(reference_trace)<CAP[players]-1:
                    assert trace==reference_trace
                    continue
                row_index=CAP[players]-2
                ref=reference_trace[row_index]
                trial=trace[row_index]
                assert ref[0]==trial[0]
                orig=tuple(v for _,v in ref[1])
                new=tuple(v for _,v in trial[1])
                if orig==new:
                    if ref!=trial:
                        raise AssertionError("changed mid with identical physical row")
                    continue
                differences=[seat for seat in range(players) if orig[seat]!=new[seat]]
                assert len(differences)==1,(players,seed,mode,differences)
                seat=differences[0]
                target=ref[0]
                before=orig[seat]
                after=new[seat]
                prior=reference_trace[:row_index]
                used=Counter(v for _,row,_ in prior for _,v in row)
                assert used[target]==2 and target in original[seat]
                assert (after==target if mode=="spend" else before==target)
                other=before if mode=="spend" else after
                assert other!=target
                category="obsolete" if other<target else "future"
                if mode=="reserve":
                    assert trial[2]<=ref[2],(seed,target,ref,trial)
                else:
                    assert trial[2]>=ref[2],(seed,target,ref,trial)
                key=("rescue" if won and not reference_won else
                     "regression" if reference_won and not won else
                     "both_win" if won else "both_lose")
                summary[mode][category+"_"+key]+=1
                summary[mode]["interventions"]+=1
                summary[mode][key]+=1
                if players in (5,6):
                    off_ref=tail_forced(original,prior,orig)
                    off_new=tail_forced(original,prior,new)
                    assert off_ref[0]==reference_won
                    assert off_new[0]==won
                    assert off_ref[1]==ref[2] and off_new[1]==trial[2]
                    final_ref=list(off_ref[2])
                    final_new=list(off_new[2])
                    # H509: withholding the monopoly t for an obsolete
                    # card cannot turn baseline defeat into victory.
                    if mode=="reserve" and category=="obsolete":
                        assert not(won and not reference_won)
                    if mode=="spend" and category=="obsolete":
                        assert not(reference_won and not won)
                else:
                    final_ref=[v for _s,v in reference_trace[-1][1]] if len(reference_trace)==7 else []
                    final_new=[v for _s,v in trace[-1][1]] if len(trace)==7 else []
                record=dict(players=players,seed=seed,mode=mode,
                    public_target=target,acting_seat=seat,
                    old_actor_rank=before,new_actor_rank=after,
                    other_rank_category=category,
                    prior_target_after_reference_row=ref[2],
                    new_target_after_modified_row=trial[2],
                    reference_win=bool(reference_won),candidate_win=bool(won),
                    outcome=key,
                    reference_penultimate=list(orig),
                    candidate_penultimate=list(new),
                    reference_terminal=list(final_ref),
                    candidate_terminal=list(final_new))
                intervention_records.append(record)
                pooled[(mode,category,key)]+=1
    counts={mode:dict(sorted(summary[mode].items())) for mode in ("spend","reserve")}
    assert {mode:summary[mode]["interventions"] for mode in counts}=={
      mode:source["variants"][str(players)]["changed"][mode]
      for mode in ("spend","reserve")}
    assert len(intervention_records)==sum(x.get("interventions",0) for x in counts.values())
    result=dict(experiment="H608",players=players,
                scope="secondary analysis of H607 original 120/count, no new deals",
                original_complete_games_checked=120*3,
                immutable_source_run=source["source_run_id"],
                interventions=len(intervention_records),
                category_outcome=counts,
                records=intervention_records)
    print("H608_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",required=True,type=int,choices=(4,5,6))
    args=parser.parse_args()
    audit(args.players)
