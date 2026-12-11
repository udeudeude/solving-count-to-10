"""H512 independent literal H511 original-deck physical and archive/tamper audit.

Separately implemented H453 dealer/scorer, not H511's game.play/deal/scorer.
Legal candidate actions are replayed; hidden cards used ONLY by forensic scorer.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal, independent_game
from standard_champions import champion_standard
from h506_target_monopoly import MonopolyTarget
from h511_reserved_monopoly_exchange import BLOCKS, MODES, ReservedMonopoly

ARCHIVE=Path(__file__).with_name("H512_CAPTURED_H511_ORIGINAL_RECORDS.json")
SOURCE_RUN=48812297407
ROUNDS={4:7,5:6,6:5}


def exact_p(r,d):
    k=r+d
    return min(1., 2*sum(comb(k,i) for i in range(min(r,d)+1))/(2**k)) if k else 1.


def blocks():
    source=json.loads(ARCHIVE.read_text())
    assert source["source_run_id"]==SOURCE_RUN
    assert source["all_seven_jobs_success"] is True
    original=source["original_blocks"]
    assert len(original)==6
    assert {(b["players"],b["start"]) for b in original}=={
        (n,s) for n,pair in BLOCKS.items() for s in pair}
    return original


def validate(b):
    n,start=b["players"],b["start"]
    assert n in BLOCKS and start in BLOCKS[n]
    assert b["games"]==300 and b["experiment"]=="H511"
    assert b["original_deal_replayed"] and b["independent_scorer"]
    assert set(b["flags_hex"])==set(MODES)
    flags={}
    for m in MODES:
        raw=b["flags_hex"][m]
        assert type(raw) is str and raw==raw.lower() and len(raw)==600
        values=list(bytes.fromhex(raw))
        assert len(values)==300 and all(q in (0,1) for q in values)
        assert sum(values)==b["wins"][m]
        flags[m]=values
    for m in MODES[1:]:
        r=sum(a==1 and c==0 for a,c in zip(flags[m],flags["champion"]))
        d=sum(a==0 and c==1 for a,c in zip(flags[m],flags["champion"]))
        assert b["against_champion"][m]=={
            "rescues":r,"regressions":d,"net":r-d,
            "paired_two_sided_p":exact_p(r,d)}
        change=b["changes"][m]
        for kind in ("rank_","round_","seat_","proposed_","owned_"):
            if m.startswith("reserve_"):
                assert sum(q for k,q in change.items() if k.startswith(kind))==change.get("total",0)
        if m.startswith("h506_"):
            for kind in ("target_","round_","seat_","proposed_","owned_"):
                assert sum(q for k,q in change.items() if k.startswith(kind))==change.get("total",0)
        assert b["observed"].get(m+"_different",0)<=300
    for m in MODES:
        deaths=b["extinction"][m]
        assert deaths.get("dead",0)+deaths.get("horizon_not_publicly_dead",0)==300-b["wins"][m]
        assert deaths.get("before_last_row",0)<=deaths.get("dead",0)
        for prefix in ("rank_","round_","target_"):
            assert sum(q for k,q in deaths.items() if k.startswith(prefix))==deaths.get("dead",0)
    return flags


def independently_fatal(trace):
    """Public-only autopsy with a different implementation from H511."""
    exhausted=[0]*11
    for turn, (before,moves,after) in enumerate(trace,1):
        for seat,value in moves:
            exhausted[value]+=1
        if after<=10:
            for value in range(after,11):
                if exhausted[value]==3:
                    return turn,value,after
    return None


def replay_original(b):
    flags=validate(b)
    n,start=b["players"],b["start"]
    seen={m:Counter() for m in MODES[1:]}
    fallback={m:Counter() for m in MODES[1:]}
    extinction={m:Counter() for m in MODES}
    obs=Counter()
    witnesses={}
    fatal_mechanism={m:Counter() for m in MODES}
    for i in range(300):
        seed=start+i
        deal=independent_deal(n,seed)
        outcomes={}
        agents={}
        for mode in MODES:
            if mode=="champion":
                policy=champion_standard(n)
            elif mode.startswith("h506_"):
                policy=MonopolyTarget(n,"all_any" if mode.endswith("any") else "all_obsolete")
            else:
                policy=ReservedMonopoly(n,mode)
            result,trace=independent_game(deal,policy,seed)
            agents[mode]=policy
            outcomes[mode]=(result,trace)
            assert result==flags[mode][i],(seed,mode,"forged original winner")
            if mode!="champion":
                seen[mode].update(policy.changes)
                fallback[mode].update(policy.fallback if mode.startswith("h506_") else policy.fallbacks)
            fatal=independently_fatal(trace)
            if fatal:
                assert not result
                row,rank,target=fatal
                # Purely public forensic classification: how many physical
                # copies of the newly extinct rank were revealed THIS round?
                # One: already two public copies, last-copy spending.
                # Two: one prior public copy, simultaneous pair.
                # Three: same-round triple, no prior public copy.
                just_played=Counter(v for _,v in trace[row-1][1])[rank]
                prior=3-just_played
                assert 1<=just_played<=3
                fatal_mechanism[mode]["new_copies_"+str(just_played)]+=1
                fatal_mechanism[mode]["prior_copies_"+str(prior)]+=1
                extinction[mode]["dead"]+=1
                extinction[mode]["round_"+str(row)]+=1
                extinction[mode]["rank_"+str(rank)]+=1
                extinction[mode]["target_"+str(target)]+=1
                if row<ROUNDS[n]:
                    extinction[mode]["before_last_row"]+=1
            elif not result:
                extinction[mode]["horizon_not_publicly_dead"]+=1
        original=outcomes["champion"][1]
        for mode in MODES[1:]:
            trace=outcomes[mode][1]
            p=agents[mode]
            if trace!=original:
                obs[mode+"_history_diverged"]+=1
                if outcomes[mode][0]>outcomes["champion"][0]:
                    witnesses.setdefault(mode+"_rescue",seed)
                if outcomes[mode][0]<outcomes["champion"][0]:
                    witnesses.setdefault(mode+"_regression",seed)
            proof=p.first_change
            if proof is None:
                assert trace==original,(seed,mode,"unexplained divergence")
                continue
            obs[mode+"_different"]+=1
            idx,seat,target,proposal,owned,public=proof
            assert original[:idx]==trace[:idx],(seed,mode,"false original prefix")
            assert original[idx][0]==trace[idx][0]==target
            assert dict(original[idx][1])[seat]==proposal
            assert dict(trace[idx][1])[seat]==target
            remaining=Counter(deal[seat])
            publicly=Counter()
            for _,played,_ in original[:idx]:
                for s,v in played:
                    publicly[v]+=1
                    if s==seat:
                        remaining[v]-=1
            assert remaining[target]==owned
            assert publicly[target]==public and owned+public==3
            assert original[idx][2]==target
            assert trace[idx][2]>target
            if mode=="reserve_obsolete" or mode=="h506_all_obsolete":
                assert proposal<target
            if mode=="reserve_future":
                assert proposal>target
            if mode.startswith("reserve_"):
                assert not (n==4 and idx>=6)
                if idx+1<len(trace):
                    # An explicitly reserved original physical card must be
                    # revealed at the seat's very next ACTUAL row.
                    assert dict(trace[idx+1][1])[seat]==proposal
        if (i+1)%100==0:
            print("H512_PROGRESS",n,start,i+1,flush=True)
    for m in MODES[1:]:
        assert dict(seen[m])==b["changes"][m],(n,start,m,"certificate totals")
        assert dict(fallback[m])==b["fallback"][m],(n,start,m,"fallback totals")
    for m in MODES:
        assert dict(extinction[m])==b["extinction"][m],(n,start,m,"fatal autopsy")
    assert dict(obs)==b["observed"],(n,start,"public changed histories")
    assert witnesses==b["examples"],(n,start,"original causal examples")
    return {"source":"H511","audit":"H512","players":n,"start":start,
            "original_games":300,"independent_physical_replay":"PASS",
            "public_extinction":dict(extinction["champion"]),
            "fatal_mechanism":dict(fatal_mechanism["champion"]),
            "witnesses":witnesses}


def skeptical():
    for b in blocks():
        validate(b)
        for name,change in (
            ("bad-win-byte", lambda c:c["flags_hex"].__setitem__(
                "champion","02"+c["flags_hex"]["champion"][2:])),
            ("false-wins", lambda c:c["wins"].__setitem__(
                "champion",c["wins"]["champion"]+1)),
            ("forged-p", lambda c:c["against_champion"]["reserve_any"].__setitem__(
                "paired_two_sided_p",-1.)),
            ("false-certificate-total",lambda c:c["changes"]["reserve_any"].__setitem__(
                "total",999)),
            ("public-extinction-mutation",lambda c:c["extinction"]["champion"].__setitem__(
                "dead",999)),
        ):
            c=copy.deepcopy(b)
            change(c)
            try:validate(c)
            except (AssertionError,ValueError):pass
            else:raise AssertionError("corrupt archive accepted: "+name)
    print("H512_SKEPTICAL_COMPLETE 6 original archives, five corruptions",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--audit-only",action="store_true")
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--start",type=int)
    a=p.parse_args()
    skeptical()
    if not a.audit_only:
        b=next(x for x in blocks() if
               x["players"]==a.players and x["start"]==a.start)
        print("H512_PHYSICAL "+json.dumps(replay_original(b),sort_keys=True),flush=True)
