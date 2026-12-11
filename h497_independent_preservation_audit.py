"""H497 second-source exact audit for H495 original frozen preservation.

Reconstructs physical deck and simultaneous rows with H453 independent engine,
not game.deal/play, h495.trial, or the original H495 physical replay.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal, independent_game
from h495_preserve_last_copy import BLOCKS, MODES, PHASE, PreserveLastCopy
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H497_CAPTURED_H495_ORIGINAL_RECORDS.json")
SOURCE_RUN_ID = 48782604956


def paired_p(rescues, regressions):
    k = rescues + regressions
    if not k:
        return 1.0
    return min(1.0, 2 * sum(comb(k,j) for j in
                           range(min(rescues,regressions)+1)) / 2**k)


def blocks():
    data=json.loads(ARCHIVE.read_text())
    assert data["source_run_id"] == SOURCE_RUN_ID
    assert data["all_seven_jobs_success"] is True
    rows=data["original_blocks"]
    assert len(rows)==6
    assert {(x["players"],x["start"]) for x in rows} == {
        (n,s) for n,starts in BLOCKS.items() for s in starts}
    return rows


def validate(block):
    n,start=block["players"],block["start"]
    assert n in BLOCKS and start in BLOCKS[n]
    assert block["experiment"] == "H495" and block["games"] == 300
    assert block["original_deal_replayed"] is True
    assert set(block["flags_hex"]) == set(MODES)
    flags = {}
    for mode in MODES:
        raw=block["flags_hex"][mode]
        assert len(raw)==600 and raw==raw.lower()
        f=list(bytes.fromhex(raw))
        assert len(f)==300 and all(c in (0,1) for c in f)
        assert sum(f)==block["wins"][mode]
        flags[mode]=f
    for mode in MODES[1:]:
        x,y=flags[mode],flags["champion"]
        r=sum(a==1 and b==0 for a,b in zip(x,y))
        d=sum(a==0 and b==1 for a,b in zip(x,y))
        p=block["against_champion"][mode]
        assert p["rescues"]==r and p["regressions"]==d
        assert p["net"]==r-d and p["net"]==block["wins"][mode]-block["wins"]["champion"]
        assert abs(p["paired_two_sided_p"]-paired_p(r,d)) < 1e-14
        changes=block["changes"][mode]
        total=changes.get("total",0)
        for prefix in ("seat_","target_","held_","spent_obsolete_"):
            assert sum(v for k,v in changes.items() if k.startswith(prefix))==total
        assert block["observed"].get(mode+"_history_changed",0)<=total
    return flags


def physical(block):
    flags=validate(block)
    n,start=block["players"],block["start"]
    changes={m:Counter() for m in MODES[1:]}
    observed=Counter()
    mechanisms=Counter()
    witnesses={}
    for i in range(300):
        seed=start+i
        hands=independent_deal(n,seed)
        policies={"champion":champion_standard(n)}
        policies.update({m:PreserveLastCopy(n,m) for m in MODES[1:]})
        hist={}
        for mode in MODES:
            won,rows=independent_game(hands,policies[mode],seed)
            assert int(won)==flags[mode][i],(n,seed,mode,"source winner mismatch")
            hist[mode]=rows
            if mode!="champion":
                changes[mode].update(policies[mode].changes)
        baseline=hist["champion"]
        phase=PHASE[n]
        if len(baseline)>phase:
            observed["target_"+str(baseline[phase][0])]+=1
        for mode in MODES[1:]:
            other=hist[mode]
            assert other[:min(phase,len(other),len(baseline))] == (
                baseline[:min(phase,len(other),len(baseline))]),(
                n,seed,mode,"changed shared opening")
            if other==baseline:
                continue
            observed[mode+"_history_changed"]+=1
            assert len(baseline)>phase and len(other)>phase
            target=baseline[phase][0]
            assert 4<=target<=9 and target==other[phase][0]
            before=dict(baseline[phase][1])
            after=dict(other[phase][1])
            altered=[seat for seat in range(n) if before[seat]!=after[seat]]
            assert altered
            spent=Counter(card for _,row,_ in baseline[:phase] for _,card in row)
            for seat in altered:
                future=before[seat]
                obsolete=after[seat]
                assert obsolete<target<future
                if mode in ("last_copy","last_copy_far"):
                    assert spent[future]==2
                if mode=="last_copy_far":
                    assert future>=target+2
                if mode=="scarce_copy":
                    assert spent[future]>=1
                if baseline[phase][2]>future:
                    mechanisms[mode+"_withheld_card_counted_in_champion_row"]+=1
                else:
                    mechanisms[mode+"_withheld_card_not_counted_in_champion_row"]+=1
                mechanisms[mode+"_changed_seat_actions"]+=1
            if flags[mode][i]==0 and flags["champion"][i]==1:
                mechanisms[mode+"_regressions"]+=1
                witnesses.setdefault(mode+"_regression",seed)
            if flags[mode][i]==1 and flags["champion"][i]==0:
                mechanisms[mode+"_rescues"]+=1
                witnesses.setdefault(mode+"_rescue",seed)
    for mode in MODES[1:]:
        assert dict(changes[mode])==block["changes"][mode],(
            n,start,mode,"change counter mismatch")
    for key in set(observed)|set(block["observed"]):
        if key in block["observed"]:
            assert observed[key]==block["observed"][key],(
                n,start,key,"public target count mismatch")
    for mode in MODES[1:]:
        assert mechanisms[mode+"_changed_seat_actions"]==changes[mode].get("total",0)
        assert mechanisms[mode+"_regressions"]==block["against_champion"][mode]["regressions"]
        assert mechanisms[mode+"_rescues"]==block["against_champion"][mode]["rescues"]
    return {"experiment":"H497","players":n,"start":start,
            "games":300,"independent_replay":"PASS",
            "mechanisms":dict(mechanisms),"witnesses":witnesses}


def skeptical():
    rows=blocks()
    for original in rows:
        validate(original)
        for name, mutate in (
            ("invalid winner byte",lambda x:x["flags_hex"].__setitem__(
                "champion","02"+x["flags_hex"]["champion"][2:])),
            ("wrong winner sum",lambda x:x["wins"].__setitem__(
                "champion",x["wins"]["champion"]+1)),
            ("wrong paired p",lambda x:x["against_champion"]["last_copy"].__setitem__(
                "paired_two_sided_p",-0.1)),
            ("bad total",lambda x:x["changes"]["last_copy"].__setitem__(
                "total",999)),
        ):
            modified=copy.deepcopy(original)
            mutate(modified)
            try:
                validate(modified)
            except (AssertionError,ValueError):
                pass
            else:
                raise AssertionError("H497 archive corruption escaped "+name)
    print("H497_SKEPTICAL_COMPLETE all six source blocks and corruption tests",flush=True)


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
        print("H497_PHYSICAL "+json.dumps(physical(block),sort_keys=True),flush=True)
