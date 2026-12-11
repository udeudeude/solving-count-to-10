"""H456: independent physical original-deck and tamper audit of H455.

Input is immutable literal H455 source job payloads. The physical simulator
comes from H453, which independently implements all 30-card original rules
rather than calling the shared game.play, deal or replay functions.
"""
import argparse
from collections import Counter
import copy
import json
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal, independent_game
from h450_public_filler_bank import H450Scarcity
from h455_strict_filler_repair import H455Strict, STAGE, STARTS
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H456_CAPTURED_H455_ORIGINAL_RECORDS.json")
MODES = ("champion","strict_nominee","strict_broadcast","old_nominee","old_broadcast")
FIELDS = MODES + tuple(m+"_changed" for m in MODES[1:])


def blocks():
    root = json.loads(ARCHIVE.read_text())
    assert root["source_run_id"] == 48681051489
    assert len(root["blocks"]) == 6
    return root["blocks"]


def verify_source(b):
    n, start = b["players"], b["start"]
    assert n in STARTS and start in STARTS[n] and b["games"] == 300
    assert b["original_deck_verified"] is True and b["full_games_replayed"] is True
    flags={}
    for k in FIELDS:
        s=b["flags_hex"][k]
        assert len(s)==600 and s==s.lower()
        flags[k]=list(bytes.fromhex(s))
        assert len(flags[k])==300 and all(v in (0,1) for v in flags[k])
    for mode in MODES:
        assert b["wins"][mode] == sum(flags[mode])
    for mode in MODES[1:]:
        a,c=flags[mode],flags["champion"]
        rescue=sum(x==1 and y==0 for x,y in zip(a,c))
        regress=sum(x==0 and y==1 for x,y in zip(a,c))
        discord=rescue+regress
        p=min(1,2*sum(comb(discord,i) for i in
            range(min(rescue,regress)+1)) / (2**discord)) if discord else 1
        for key,value in {"rescues":rescue,"regressions":regress,
                         "net":rescue-regress,"discordant":discord}.items():
            assert b["paired"][mode][key] == value, (n,start,mode,key)
        assert abs(b["paired"][mode]["exact_two_sided_p"]-p)<1e-14
        assert sum(flags[mode+"_changed"]) == b["mechanisms"].get(mode+"_changed",0)
        for new,old,changed in zip(a,c,flags[mode+"_changed"]):
            assert new==old or changed==1
    return flags


def mirror(b):
    n, start=b["players"], b["start"]
    f=verify_source(b)
    action_counts=Counter()
    mechanism_diagnostics=Counter()
    first={}
    for i in range(300):
        seed=start+i
        original=independent_deal(n,seed)
        agents={
            "champion":champion_standard(n),
            "strict_nominee":H455Strict(n,"nominee"),
            "strict_broadcast":H455Strict(n,"broadcast"),
            "old_nominee":H450Scarcity(n,"nominee"),
            "old_broadcast":H450Scarcity(n,"broadcast")}
        actual={}
        for mode in MODES:
            won,hist=independent_game(original,agents[mode],seed)
            assert f[mode][i]==won, (seed,mode,"winner")
            actual[mode]=hist
        baseline=actual["champion"]
        for mode in MODES[1:]:
            hist=actual[mode]
            changed=int(hist!=baseline)
            assert changed==f[mode+"_changed"][i], (seed,mode,"changed")
            assert hist[:STAGE[n]]==baseline[:STAGE[n]]
            if not changed:
                continue
            action_counts[mode+"_changed"]+=1
            before_target=baseline[STAGE[n]][0]
            assert hist[STAGE[n]][0]==before_target
            before=dict(baseline[STAGE[n]][1])
            after=dict(hist[STAGE[n]][1])
            old_target_count=sum(v==before_target for v in before.values())
            new_target_count=sum(v==before_target for v in after.values())
            assert new_target_count > old_target_count
            if old_target_count == 0 and new_target_count == 1:
                mechanism_diagnostics[mode+"_created_singleton_target"] += 1
            elif old_target_count == 1 and new_target_count >= 2:
                mechanism_diagnostics[mode+"_spoiled_singleton_target"] += 1
            else:
                mechanism_diagnostics[mode+"_other_target_multiplicity"] += 1
            if f["champion"][i] and not f[mode][i]:
                mechanism_diagnostics[mode+"_regressions"] += 1
                if old_target_count == 1 and new_target_count >= 2:
                    mechanism_diagnostics[mode+"_regressions_spoiled_singleton"] += 1
            if f[mode][i] and not f["champion"][i]:
                mechanism_diagnostics[mode+"_rescues"] += 1
            for seat in range(n):
                if before[seat] == after[seat]:
                    continue
                assert after[seat] == before_target
                if before[seat] < before_target:
                    action_counts[mode+"_obsolete_moves"]+=1
                else:
                    assert before[seat] > before_target
                    action_counts[mode+"_future_moves"]+=1
                    first.setdefault(mode+"_future_seed",seed)
                    assert mode.startswith("old_"), ("strict future-rank swap", seed)
    for key in set(action_counts)|set(b["mechanisms"]):
        assert action_counts[key] == b["mechanisms"].get(key,0),(
            n,start,key,action_counts[key],b["mechanisms"].get(key,0))
    return dict(players=n,start=start,original_replay="PASS",
                mechanisms=dict(action_counts),
                target_multiplicity_diagnostics=dict(mechanism_diagnostics),
                witnesses=first)


def audit_archive():
    bs=blocks()
    assert {(b["players"],b["start"]) for b in bs} == {
        (n,start) for n,starts in STARTS.items() for start in starts}
    for b in bs:
        verify_source(b)
        for name,alter in (
            ("invalid winner",lambda d:d["flags_hex"].__setitem__(
                "champion","ff"+d["flags_hex"]["champion"][2:])),
            ("wrong winner sum",lambda d:d["wins"].__setitem__(
                "champion",d["wins"]["champion"]+1)),
            ("forged p",lambda d:d["paired"]["strict_nominee"].__setitem__(
                "exact_two_sided_p",-1)),
            ("forged change count",lambda d:d["mechanisms"].__setitem__(
                "strict_nominee_changed",999)),
        ):
            bad=copy.deepcopy(b);alter(bad)
            try:
                verify_source(bad)
            except (AssertionError,ValueError):
                continue
            raise AssertionError("tamper escaped "+name)
    print("H456_SOURCE_ARCHIVE_TAMPER_PASS 1800 original paired physical games",flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--audit-all",action="store_true")
    ap.add_argument("--players",type=int,choices=(4,5,6))
    ap.add_argument("--start",type=int)
    a=ap.parse_args()
    audit_archive()
    if not a.audit_all:
        b=next(x for x in blocks() if x["players"]==a.players
               and x["start"]==a.start)
        print("H456_PHYSICAL "+json.dumps(mirror(b),sort_keys=True),flush=True)
