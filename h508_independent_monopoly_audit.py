"""H508: second-source original physical audit of frozen H506 target monopoly.

The original full 30-card dealer and simultaneous row scorer below come from
H453, not H506/game.play. The policy remains the frozen H506 candidate;
all hidden-hand checking is performed only AFTER each complete game replay.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal, independent_game
from h506_target_monopoly import BLOCKS, MODES, PHASE, MonopolyTarget
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H508_CAPTURED_H506_ORIGINAL_RECORDS.json")
SOURCE_RUN_ID = 48801325049


def exact_p(r,d):
    n=r+d
    if not n: return 1.0
    return min(1.0,2*sum(comb(n,j) for j in range(min(r,d)+1))/2**n)


def source_blocks():
    data=json.loads(ARCHIVE.read_text())
    assert data["source_run_id"]==SOURCE_RUN_ID
    assert data["all_seven_jobs_success"] is True
    rows=data["original_blocks"]
    assert len(rows)==6
    assert {(r["players"],r["start"]) for r in rows}=={
        (n,s) for n,pair in BLOCKS.items() for s in pair}
    return rows


def validate(b):
    n,start=b["players"],b["start"]
    assert n in BLOCKS and start in BLOCKS[n]
    assert b["experiment"]=="H506" and b["games"]==300
    assert b["original_deal_replayed"] is True
    assert set(b["flags_hex"])==set(MODES)
    flags={}
    for m in MODES:
        raw=b["flags_hex"][m]
        assert isinstance(raw,str) and len(raw)==600 and raw==raw.lower()
        values=list(bytes.fromhex(raw))
        assert len(values)==300 and all(v in (0,1) for v in values)
        assert sum(values)==b["wins"][m]
        flags[m]=values
    for m in MODES[1:]:
        a,base=flags[m],flags["champion"]
        rescue=sum(x==1 and y==0 for x,y in zip(a,base))
        regression=sum(x==0 and y==1 for x,y in zip(a,base))
        row=b["against_champion"][m]
        assert row["rescues"]==rescue and row["regressions"]==regression
        assert row["net"]==rescue-regression
        assert b["wins"][m]-b["wins"]["champion"]==rescue-regression
        assert abs(row["paired_two_sided_p"]-exact_p(rescue,regression))<1e-14
        changes=b["changes"][m]
        for prefix in ("seat_","target_","round_","owned_","proposed_"):
            assert sum(v for k,v in changes.items()
                       if k.startswith(prefix))==changes.get("total",0)
        assert b["observed"].get(m+"_change_games",0)<=changes.get("total",0)
    return flags


def physical(b):
    flags=validate(b)
    n,start=b["players"],b["start"]
    changes={m:Counter() for m in MODES[1:]}
    fallback={m:Counter() for m in MODES[1:]}
    observed=Counter()
    mechanism=Counter()
    witnesses={}
    for i in range(300):
        seed=start+i
        hands=independent_deal(n,seed)
        policies={"champion":champion_standard(n)}
        policies.update({m:MonopolyTarget(n,m) for m in MODES[1:]})
        traces={}
        for m in MODES:
            won,rows=independent_game(hands,policies[m],seed)
            assert int(won)==flags[m][i],(n,seed,m,"winner-bit mismatch")
            traces[m]=rows
            if m!="champion":
                changes[m].update(policies[m].changes)
                fallback[m].update(policies[m].fallback)
        original=traces["champion"]
        for m in MODES[1:]:
            altered=traces[m]
            proof=policies[m].first_change
            if proof is None:
                assert altered==original,(n,seed,m,"unexplained difference")
                continue
            observed[m+"_change_games"]+=1
            turn,seat,t,proposal,own,public=proof
            assert turn<len(original) and turn<len(altered)
            assert original[:turn]==altered[:turn],(n,seed,m,"changed prefix")
            assert original[turn][0]==altered[turn][0]==t
            assert original[turn][1][seat][1]==proposal and proposal!=t
            assert altered[turn][1][seat][1]==t
            assert 1<=own<=3 and 0<=public<=2 and own+public==3
            prior=Counter(v for _,moves,_ in original[:turn] for _,v in moves)
            assert prior[t]==public
            residual=Counter(hands[seat])
            for _,moves,_ in original[:turn]:
                for s,r in moves:
                    if s==seat:residual[r]-=1
            assert residual[t]==own
            # Regardless of the original champion's other simultaneous cards,
            # the certified holder is the *only* player able to play rank t.
            assert original[turn][2]==t,(n,seed,m,"baseline should stall")
            assert altered[turn][2]>t,(n,seed,m,"monopoly t must count")
            if m.startswith("terminal"): assert turn==PHASE[n]
            if m.endswith("obsolete"): assert proposal<t
            mechanism[m+"_first_change_counts_target"]+=1
            mechanism[m+"_first_change_owned_"+str(own)]+=1
            mechanism[m+"_round_"+str(turn+1)]+=1
            if altered!=original:
                observed[m+"_different_histories"]+=1
                witnesses.setdefault(m+"_different",seed)
                if flags[m][i]>flags["champion"][i]:
                    mechanism[m+"_rescues"]+=1
                    witnesses.setdefault(m+"_rescue",seed)
                elif flags[m][i]<flags["champion"][i]:
                    mechanism[m+"_regressions"]+=1
                    witnesses.setdefault(m+"_regression",seed)
            if (flags[m][i]!=flags["champion"][i]
                    and m+"_outcome_trace" not in witnesses):
                witnesses[m+"_outcome_trace"]={
                    "seed":seed,"first_differing_row":turn+1,
                    "original_selected":original[turn][1],
                    "changed_selected":altered[turn][1],
                    "original_next":original[turn][2],
                    "changed_next":altered[turn][2],
                    "original_final":original[-1][2],
                    "changed_final":altered[-1][2]}
    for m in MODES[1:]:
        assert dict(changes[m])==b["changes"][m],(n,start,m,"changes")
        assert dict(fallback[m])==b["fallback"][m],(n,start,m,"fallbacks")
        assert mechanism[m+"_rescues"]==b["against_champion"][m]["rescues"]
        assert mechanism[m+"_regressions"]==b["against_champion"][m]["regressions"]
    for k in set(observed)|set(b["observed"]):
        assert observed[k]==b["observed"].get(k,0), (n,start,k,"observed")
    return {"experiment":"H508","players":n,"start":start,
            "games":300,"independent_replay":"PASS",
            "mechanisms":dict(mechanism),"witnesses":witnesses}


def skeptical():
    for entry in source_blocks():
        validate(entry)
        for name,mutate in (
            ("invalid winner byte",lambda b:b["flags_hex"].__setitem__(
                "champion","02"+b["flags_hex"]["champion"][2:])),
            ("wrong winner total",lambda b:b["wins"].__setitem__(
                "champion",b["wins"]["champion"]+1)),
            ("false paired p",lambda b:b["against_champion"]["all_any"].__setitem__(
                "paired_two_sided_p",-1)),
            ("wrong seat-count",lambda b:b["changes"]["all_any"].__setitem__(
                "total",999)),
        ):
            damaged=copy.deepcopy(entry)
            mutate(damaged)
            try: validate(damaged)
            except (AssertionError,ValueError): pass
            else:raise AssertionError("H508 corruption passed: "+name)
    print("H508_SKEPTICAL_COMPLETE six archives and four mutation classes",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--audit-only",action="store_true")
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--start",type=int)
    a=p.parse_args()
    skeptical()
    if not a.audit_only:
        block=next(b for b in source_blocks()
                   if b["players"]==a.players and b["start"]==a.start)
        print("H508_PHYSICAL "+json.dumps(physical(block),sort_keys=True),flush=True)
