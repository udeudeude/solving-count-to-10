"""H493: independent original-deck physical and archive skeptical audit for H492.

Does not call game.deal, game.play, H492.trial or H476.replay. Reconstructs
physical original one-card deal and all simultaneous moves using H453's
separate implementation, and checks raw H492 source job winner bytes.
"""
import argparse
import copy
import json
from collections import Counter
from pathlib import Path
from math import comb

from h453_independent_h450_audit import independent_deal, independent_game
from h492_certified_rank_cascade import CertifiedCascade, MODES, PHASE, BLOCKS
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H493_CAPTURED_H492_ORIGINAL_RECORDS.json")
SOURCE_RUN_ID=48772918496


def blocks():
    data=json.loads(ARCHIVE.read_text())
    assert data["source_run_id"]==SOURCE_RUN_ID
    assert data["all_seven_jobs_success"] is True
    bs=data["original_blocks"]
    assert len(bs)==6
    assert {(b["players"],b["start"]) for b in bs} == {
        (n,start) for n,starts in BLOCKS.items() for start in starts}
    return bs


def independent_p(rescues,regressions):
    k=rescues+regressions
    return (min(1.0,2*sum(comb(k,j) for j in
                          range(min(rescues,regressions)+1))/(2**k))
            if k else 1.0)


def validate(block):
    n,start=block["players"],block["start"]
    assert n in BLOCKS and start in BLOCKS[n]
    assert block["games"]==300 and block["original_deal_replayed"] is True
    assert set(block["flags_hex"])==set(MODES)
    flags={}
    for mode in MODES:
        raw=block["flags_hex"][mode]
        assert len(raw)==600 and raw==raw.lower()
        flags[mode]=list(bytes.fromhex(raw))
        assert all(v in (0,1) for v in flags[mode]) and len(flags[mode])==300
        assert sum(flags[mode])==block["wins"][mode]
    for mode in MODES[1:]:
        a,b=flags[mode],flags["champion"]
        rescues=sum(x==1 and y==0 for x,y in zip(a,b))
        regressions=sum(x==0 and y==1 for x,y in zip(a,b))
        c=block["against_champion"][mode]
        assert c["rescues"]==rescues
        assert c["regressions"]==regressions
        assert c["net"]==rescues-regressions
        assert abs(c["paired_two_sided_p"]-independent_p(rescues,regressions))<1e-14
        assert sum(v for k,v in block["changes"][mode].items()
                   if k=="total")>=0
        assert block["changes"][mode].get("total",0)==sum(
            v for k,v in block["changes"][mode].items()
            if k.startswith("new_"))
        assert block["changes"][mode].get("total",0)==sum(
            v for k,v in block["changes"][mode].items()
            if k.startswith("target_"))
        assert block["changes"][mode].get("total",0)==sum(
            v for k,v in block["changes"][mode].items()
            if k.startswith("seat_"))
        assert block["observed"].get(mode+"_history_changed",0) <= (
            block["changes"][mode].get("total",0))
    return flags


def independent_physical(block):
    f=validate(block)
    n,start=block["players"],block["start"]
    aggregate_changes={m:Counter() for m in MODES[1:]}
    separate=Counter()
    examples={}
    for i in range(300):
        seed=start+i
        original=independent_deal(n,seed)
        policies={"champion":champion_standard(n)}
        policies.update({m:CertifiedCascade(n,m) for m in MODES[1:]})
        histories={}
        for mode in MODES:
            win, history=independent_game(original,policies[mode],seed)
            assert win==f[mode][i], (n,seed,mode,"source winner mismatch")
            histories[mode]=history
            if mode!="champion":
                aggregate_changes[mode].update(policies[mode].changes)
        first=histories["champion"]
        phase=PHASE[n]
        if len(first)>phase:
            separate["target_"+str(first[phase][0])]+=1
            if first[phase][0] in (4,5,6,7):
                separate["eligible_target_4_7"]+=1
        for mode in MODES[1:]:
            hist=histories[mode]
            assert hist[:min(phase,len(hist),len(first))] == (
                first[:min(phase,len(hist),len(first))])
            if hist==first:
                continue
            separate[mode+"_history_changed"]+=1
            assert len(first)>phase and len(hist)>phase
            target=first[phase][0]
            assert target in (4,5,6,7) and target==hist[phase][0]
            old=dict(first[phase][1])
            new=dict(hist[phase][1])
            changed_seats=[seat for seat in range(n) if old[seat]!=new[seat]]
            assert changed_seats
            for seat in changed_seats:
                assert old[seat]<target and new[seat]>=target
                spent=Counter(rank for _,moves,_ in first[:phase]
                              for _,rank in moves)
                if mode in ("cert_target","cert_cascade"):
                    assert spent[new[seat]]==2
                    # Certified numerical singleton, but it may be spent
                    # above the first gap and thus never count this round.
                    if new[seat]>=hist[phase][2]:
                        separate[mode+"_premature_certified_plays"]+=1
                    else:
                        separate[mode+"_certified_in_counted_chain"]+=1
                if mode=="cert_target":
                    assert new[seat]==target
                if mode=="cert_cascade":
                    assert target<=new[seat]<=target+3
                if mode=="rotate_claim":
                    assert seat==(target+phase)%n
                    assert new[seat]==target and spent[target] in (1,2)
            if f["champion"][i] and not f[mode][i]:
                separate[mode+"_regressions"]+=1
                examples.setdefault(mode+"_regression",seed)
            if f[mode][i] and not f["champion"][i]:
                separate[mode+"_rescues"]+=1
                examples.setdefault(mode+"_rescue",seed)
    for mode in MODES[1:]:
        assert dict(aggregate_changes[mode])==block["changes"][mode],(
            n,start,mode,aggregate_changes[mode],block["changes"][mode])
    for key in set(separate)|set(block["observed"]):
        if key in block["observed"]:
            assert separate[key]==block["observed"][key],(
                n,start,key,separate[key],block["observed"][key])
    return {"players":n,"start":start,"physical_games":300,
            "replay":"PASS","changes":{m:dict(x) for m,x in aggregate_changes.items()},
            "classification":dict(separate),"witnesses":examples}


def skeptical():
    bs=blocks()
    for b in bs:
        validate(b)
        for label,mutate in (
            ("bad literal winner",lambda x:x["flags_hex"].__setitem__(
                "champion","02"+x["flags_hex"]["champion"][2:])),
            ("wrong winner sum",lambda x:x["wins"].__setitem__(
                "champion",x["wins"]["champion"]+1)),
            ("wrong paired p",lambda x:x["against_champion"]["cert_cascade"].__setitem__(
                "paired_two_sided_p",-0.1)),
            ("wrong action total",lambda x:x["changes"]["cert_cascade"].__setitem__(
                "total",999)),
        ):
            bad=copy.deepcopy(b)
            mutate(bad)
            try: validate(bad)
            except (AssertionError,ValueError):
                pass
            else: raise AssertionError("archive tamper escaped: "+label)
    print("H493_SKEPTICAL_COMPLETE 1800 original source flags and deliberate corruption",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--audit-only",action="store_true")
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--start",type=int)
    a=p.parse_args()
    skeptical()
    if not a.audit_only:
        b=next(x for x in blocks() if x["players"]==a.players
               and x["start"]==a.start)
        print("H493_PHYSICAL "+json.dumps(independent_physical(b),sort_keys=True),flush=True)
