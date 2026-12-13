"""H618 original-physical all-rescue mechanisms from fixed H617 source flags.

Outcomes and attribution are replayed under the existing five legal policies.
True original opponent cards are read only AFTER completing the play, in an
offline auditor, NEVER inside an agent policy.
"""
from collections import Counter
from pathlib import Path
from random import Random
import json

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h609_public_parity_turnstile import H609ParityTempo
from h611_weighted_holder_atlas import LearnedTurnstile, public_source, CAP
from h614_pooled_obsolete_original import ObsoleteOnlyGlobal
from h617_single_arm_oracle_envelope import analyze, blocks, flags, ARMS


def masks(n):
    if n == 5:
        archive=json.loads(Path("H614_CAPTURED_VERIFIED_FOUR_FIVE.json").read_text())
        records=next(v["source_results"] for v in archive["source_job_records"]
                     if v["variant"]=="FIVE")
    elif n == 6:
        records=json.loads(Path("H614_CAPTURED_VERIFIED_SIX.json").read_text())["studies"]
    else:
        raise ValueError("only legal FIVE/SIX complete-game source")
    pairs={(d["global_mask"],tuple(d["source_masks"])) for d in records}
    assert len(pairs)==1 and all(d["variant"]==n for d in records)
    return next(iter(pairs))


def policies(n):
    mask,sources=masks(n)
    return {
        "champion":champion_standard(n),
        "source":LearnedTurnstile(n,sources),
        "global":LearnedTurnstile(n,(mask,)*n),
        "obsolete_only":ObsoleteOnlyGlobal(n,mask),
        "parity":H609ParityTempo(n,"turnstile"),
    }


def actual_audit(n, seed, expected_winners):
    if n not in (5,6):
        raise ValueError("FIVE/SIX complete games only")
    originals=deal(n,Random(seed))
    assert tuple(map(len,originals))==(30//n,)*n
    assert Counter(v for h in originals for v in h)==Counter(
        {v:3 for v in range(1,11)})
    cap=CAP[n]
    traces={}
    outcomes={}
    for name,policy in policies(n).items():
        won,trace=play(originals,policy,Random(seed+10000000),
                       trace=True,cards_per_turn=1)
        assert (independent_replay(originals,trace)>10)==won
        assert len(trace)<=cap and (won or len(trace)==cap)
        assert all(tuple(seat for seat,v in row)==tuple(range(n))
                   for _before,row,_after in trace)
        traces[name]=trace
        outcomes[name]=int(won)
    assert outcomes["champion"]==0
    assert {name for name in ARMS[1:] if outcomes[name]}==set(expected_winners)
    idx=cap-2
    prefix=traces["champion"][:idx]
    assert all(trace[:idx]==prefix for trace in traces.values())
    before=traces["champion"][idx][0]
    assert before==prefix[-1][2]
    source=public_source(prefix,before)
    assert source is not None, "all interventions must have a public source"
    already=Counter(v for _t,row,_a in prefix for _seat,v in row)
    remain=[Counter(hand) for hand in originals]
    for _t,row,_a in prefix:
        for seat,val in row:
            assert remain[seat][val]>0
            remain[seat][val]-=1
    assert already[before]==1
    holders=[s for s in range(n) if remain[s][before]>0]
    assert sum(remain[s][before] for s in range(n))==2
    ownership=("private_double" if len(holders)==1 else "split")
    if ownership=="private_double":
        assert remain[holders[0]][before]==2
    else:
        assert len(holders)==2

    def exposed(trace):
        # Penultimate rows are accessible, and final rows only if played.
        step=trace[idx]
        assert step[0]==before
        vals=tuple(v for _seat,v in step[1])
        spent=already+Counter(vals)
        assert all(spent[v]<=3 for v in range(1,11))
        return dict(
            row=list(vals),target_after=step[2],
            final_row=([v for _seat,v in trace[idx+1][1]]
                       if len(trace)>idx+1 else None),
            final_target=(trace[-1][2]),
            dead_needed_after=[v for v in range(step[2],11) if spent[v]==3],
            spent_at_penultimate={str(v):spent[v] for v in range(before,11)
                                  if spent[v]})
    rec={name:exposed(trace) for name,trace in traces.items()}
    champion_spent=already+Counter(rec["champion"]["row"])
    for name,row in rec.items():
        spent=already+Counter(row["row"])
        row["saved_required_copies_vs_champion"]=[
            v for v in range(before,11)
            if champion_spent[v]==3 and spent[v]<3]
        row["progress_delta_vs_champion"]=(
            row["target_after"]-rec["champion"]["target_after"])
        row["winner"]=bool(outcomes[name])
    return dict(count=n,seed=seed,public_target=before,
                public_emitter=source,offline_remaining_target_ownership=ownership,
                offline_target_holders=holders,
                actual_winning_alternatives=list(expected_winners),
                rows=rec)


def study(n):
    if n not in (5,6):
        raise ValueError("FIVE/SIX original-only")
    oracle=analyze(n)
    cases=oracle["all_champion_loss_rescues"]
    results=[actual_audit(n,int(seed),winners)
             for seed,winners in sorted(cases.items(),key=lambda x:int(x[0]))]
    assert len(results)==(8 if n==5 else 7)
    exclusive_source=[
        r for r in results
        if r["actual_winning_alternatives"]==["source"]
    ]
    stats={
        "source_only_cases":len(exclusive_source),
        "source_only_faster":sum(
            r["rows"]["source"]["progress_delta_vs_champion"]>0
            for r in exclusive_source),
        "source_only_same_tempo":sum(
            r["rows"]["source"]["progress_delta_vs_champion"]==0
            for r in exclusive_source),
        "source_only_slower":sum(
            r["rows"]["source"]["progress_delta_vs_champion"]<0
            for r in exclusive_source),
        "source_only_any_saved_needed_rank":sum(bool(
            r["rows"]["source"]["saved_required_copies_vs_champion"])
            for r in exclusive_source),
        "source_only_ownership_types":dict(Counter(
            r["offline_remaining_target_ownership"] for r in exclusive_source)),
    }
    output=dict(experiment="H618 exact retrospective original physical",
                count=n,cases=results,stats=stats,
                limits=("Selected H614 outcome-rescue cases ONLY; all real "
                        "policies legal but offline oracle and holder labels "
                        "ILLEGAL as live information. No fresh efficacy test."))
    print("H618_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__=="__main__":
    for n in (5,6):
        study(n)
