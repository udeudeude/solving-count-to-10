"""H500 second-source original-deck physical replay of H499 private gate.

Independent physical dealer/runner from H453; not game.deal/play or H499.trial.
All winner vectors come literally from the frozen successful H499 source jobs.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal, independent_game
from h499_private_chain_gate import BLOCKS, MODES, PHASE, PrivateGate
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H500_CAPTURED_H499_ORIGINAL_RECORDS.json")
SOURCE_RUN_ID=48792092319


def paired_p(rescues, regressions):
    n=rescues+regressions
    if not n: return 1.0
    return min(1.0, 2*sum(comb(n,i) for i in
                        range(min(rescues,regressions)+1))/2**n)


def blocks():
    data=json.loads(ARCHIVE.read_text())
    assert data["source_run_id"]==SOURCE_RUN_ID
    assert data["all_seven_jobs_success"] is True
    rows=data["original_blocks"]
    assert len(rows)==6
    assert {(x["players"],x["start"]) for x in rows} == {
        (n,s) for n,starts in BLOCKS.items() for s in starts}
    return rows


def validate(block):
    n,start=block["players"],block["start"]
    assert n in BLOCKS and start in BLOCKS[n]
    assert block["experiment"]=="H499" and block["games"]==300
    assert block["original_deal_replayed"] is True
    assert set(block["flags_hex"])==set(MODES)
    flags={}
    for mode in MODES:
        hx=block["flags_hex"][mode]
        assert len(hx)==600 and hx==hx.lower()
        flags[mode]=list(bytes.fromhex(hx))
        assert all(x in (0,1) for x in flags[mode])
        assert sum(flags[mode])==block["wins"][mode]
    for mode in MODES[1:]:
        a,b=flags[mode],flags["champion"]
        r=sum(x==1 and y==0 for x,y in zip(a,b))
        d=sum(x==0 and y==1 for x,y in zip(a,b))
        p=block["against_champion"][mode]
        assert (r,d,r-d)==(p["rescues"],p["regressions"],p["net"])
        assert p["net"]==block["wins"][mode]-block["wins"]["champion"]
        assert abs(p["paired_two_sided_p"]-paired_p(r,d))<1e-14
        changes=block["changes"][mode]
        count=changes.get("total",0)
        for prefix in ("seat_","target_","gap_","future_","cert_future_"):
            assert sum(v for k,v in changes.items() if k.startswith(prefix))==count
        assert block["observed"].get(mode+"_changed_games",0)<=count
        if mode in ("double_cert_current","double_cert_gap"):
            assert d==0
            if n==4: assert r==0
    return flags


def physical(block):
    flags=validate(block)
    n,start=block["players"],block["start"]
    changes={m:Counter() for m in MODES[1:]}
    observed=Counter()
    mechanisms=Counter()
    witnesses={}
    phase=PHASE[n]
    for i in range(300):
        seed=start+i
        hands=independent_deal(n,seed)
        policies={"champion":champion_standard(n)}
        policies.update({m:PrivateGate(n,m) for m in MODES[1:]})
        histories={}
        for mode in MODES:
            won,rows=independent_game(hands,policies[mode],seed)
            assert int(won)==flags[mode][i],(n,seed,mode,"winner mismatch")
            histories[mode]=rows
            if mode!="champion":
                changes[mode].update(policies[mode].changes)
        baseline=histories["champion"]
        if len(baseline)>phase:
            observed["target_"+str(baseline[phase][0])]+=1
        for mode in MODES[1:]:
            candidate=histories[mode]
            assert candidate[:min(phase,len(candidate),len(baseline))]==(
                baseline[:min(phase,len(candidate),len(baseline))]),(
                    n,seed,mode,"opening mismatch")
            if candidate==baseline: continue
            observed[mode+"_changed_games"]+=1
            assert len(baseline)>phase and len(candidate)>phase
            t=baseline[phase][0]
            assert 4<=t<=9 and t==candidate[phase][0]
            before=dict(baseline[phase][1])
            after=dict(candidate[phase][1])
            changed=[s for s in range(n) if before[s]!=after[s]]
            assert changed
            spent=Counter(v for _,row,_ in baseline[:phase] for _,v in row)
            for seat in changed:
                v,r=before[seat],after[seat]
                assert t<=r<v and spent[r]==2
                assert r in hands[seat] and v in hands[seat]
                if mode in ("double_cert_current","double_cert_gap"):
                    assert spent[v]==2
                    assert baseline[phase][2]<=r, ("monopolized rank was counted",n,seed)
                    assert flags["champion"][i]==0,("certified doomed champion won",n,seed)
                    mechanisms[mode+"_provably_fatal_champion_actions"]+=1
                if mode=="double_cert_current":
                    assert r==t
                mechanisms[mode+"_changed_seat_actions"]+=1
                mechanisms[mode+"_proposed_future_certified_"+str(int(spent[v]==2))]+=1
            if flags[mode][i]<flags["champion"][i]:
                mechanisms[mode+"_regressions"]+=1
                witnesses.setdefault(mode+"_regression",seed)
            if flags[mode][i]>flags["champion"][i]:
                mechanisms[mode+"_rescues"]+=1
                witnesses.setdefault(mode+"_rescue",seed)
    for mode in MODES[1:]:
        assert dict(changes[mode])==block["changes"][mode],(n,start,mode,"changed actions")
        assert mechanisms[mode+"_changed_seat_actions"]==changes[mode].get("total",0)
        for k in ("regressions","rescues"):
            assert mechanisms[mode+"_"+k]==block["against_champion"][mode][k]
    for key in set(observed)|set(block["observed"]):
        if key in block["observed"]:
            assert observed[key]==block["observed"][key],(n,start,key,"observed history")
    return {"experiment":"H500","players":n,"start":start,"games":300,
            "independent_replay":"PASS","mechanisms":dict(mechanisms),
            "witnesses":witnesses}


def skeptical():
    rows=blocks()
    for block in rows:
        validate(block)
        for name,mutate in (
            ("invalid byte",lambda b:b["flags_hex"].__setitem__(
                "champion","02"+b["flags_hex"]["champion"][2:])),
            ("changed win sum",lambda b:b["wins"].__setitem__(
                "champion",b["wins"]["champion"]+1)),
            ("bad p",lambda b:b["against_champion"]["double_cert_gap"].__setitem__(
                "paired_two_sided_p",-1)),
            ("bad changes",lambda b:b["changes"]["double_cert_gap"].__setitem__(
                "total",999)),
        ):
            altered=copy.deepcopy(block)
            mutate(altered)
            try:validate(altered)
            except (AssertionError,ValueError):pass
            else:raise AssertionError("H500 corruption passed: "+name)
    print("H500_SKEPTICAL_COMPLETE six original blocks; four corruption kinds",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--audit-only",action="store_true")
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--start",type=int)
    a=p.parse_args()
    skeptical()
    if not a.audit_only:
        block=next(x for x in blocks() if x["players"]==a.players
                   and x["start"]==a.start)
        print("H500_PHYSICAL "+json.dumps(physical(block),sort_keys=True),flush=True)
