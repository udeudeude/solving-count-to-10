"""H502 second-source 1800 original physical games H501 audit.

The H453 separate dealer and simulator reconstruct every original frozen seed.
Never import game.deal/play or H501.trial to validate original winner flags.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal,independent_game
from h501_global_private_veto import BLOCKS,MODES,GlobalPrivateVeto
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H502_CAPTURED_H501_ORIGINAL_RECORDS.json")
SOURCE_RUN_ID=48792592651


def paired_p(r,d):
    n=r+d
    if not n:return 1.0
    return min(1.0,2*sum(comb(n,i) for i in range(min(r,d)+1))/2**n)


def blocks():
    data=json.loads(ARCHIVE.read_text())
    assert data["source_run_id"]==SOURCE_RUN_ID
    assert data["all_seven_jobs_success"] is True
    rows=data["original_blocks"]
    assert len(rows)==6
    assert {(x["players"],x["start"]) for x in rows}=={
        (n,s) for n,starts in BLOCKS.items() for s in starts}
    return rows


def validate(block):
    n,start=block["players"],block["start"]
    assert n in BLOCKS and start in BLOCKS[n]
    assert block["experiment"]=="H501" and block["games"]==300
    assert block["original_deal_replayed"] is True
    assert set(block["flags_hex"])==set(MODES)
    flags={}
    for m in MODES:
        x=block["flags_hex"][m]
        assert len(x)==600 and x==x.lower()
        flags[m]=list(bytes.fromhex(x))
        assert all(t in (0,1) for t in flags[m])
        assert sum(flags[m])==block["wins"][m]
    for m in MODES[1:]:
        a,b=flags[m],flags["champion"]
        r=sum(x==1 and y==0 for x,y in zip(a,b))
        d=sum(x==0 and y==1 for x,y in zip(a,b))
        p=block["against_champion"][m]
        assert d==0
        assert (r,d,r-d)==(p["rescues"],p["regressions"],p["net"])
        assert p["net"]==block["wins"][m]-block["wins"]["champion"]
        assert abs(p["paired_two_sided_p"]-paired_p(r,d))<1e-14
        c=block["changes"][m]
        for prefix in ("seat_","round_","target_","blocker_","future_","spent_obsolete_"):
            assert sum(v for k,v in c.items() if k.startswith(prefix))==c.get("total",0)
        assert block["observed"].get(m+"_changed_games",0)<=c.get("total",0)
    return flags


def physical(block):
    flags=validate(block)
    n,start=block["players"],block["start"]
    observed=Counter()
    changes={m:Counter() for m in MODES[1:]}
    fallback={m:Counter() for m in MODES[1:]}
    mechanisms=Counter()
    witnesses={}
    for i in range(300):
        seed=start+i
        hands=independent_deal(n,seed)
        policies={"champion":champion_standard(n)}
        policies.update({m:GlobalPrivateVeto(n,m) for m in MODES[1:]})
        histories={}
        for m in MODES:
            won,rows=independent_game(hands,policies[m],seed)
            assert int(won)==flags[m][i],(n,seed,m,"winner byte mismatch")
            histories[m]=rows
            if m!="champion":
                changes[m].update(policies[m].changes)
                fallback[m].update(policies[m].fallback)
        baseline=histories["champion"]
        for m in MODES[1:]:
            other=histories[m]
            policy=policies[m]
            first=policy.first_veto
            if first is None:
                assert other==baseline,(n,seed,m,"changed before private veto")
                continue
            observed[m+"_first_veto_games"]+=1
            round_index,seat,t,r,v=first
            assert round_index<len(baseline) and round_index<len(other)
            assert other[:round_index]==baseline[:round_index],(
                n,seed,m,"opening diverged before certified gate")
            assert baseline[round_index][0]==t
            assert t<=r<v and baseline[round_index][1][seat][1]==v
            seen=Counter(card for _,row,_ in baseline[:round_index]
                         for _,card in row)
            assert seen[r]==2 and seen[v]==2
            own=Counter(hands[seat])
            for _,row,_ in baseline[:round_index]:
                for s,card in row:
                    if s==seat:
                        own[card]-=1
            assert own[r]>0 and own[v]>0
            assert baseline[round_index][2]<=r,(n,seed,m,"monopoly somehow counted")
            assert flags["champion"][i]==0,(n,seed,m,"baseline won despite fatal veto")
            assert other[round_index][1][seat][1]!=v
            mechanisms[m+"_provably_doomed_champion_first_vetos"]+=1
            mechanisms[m+"_first_veto_round_"+str(round_index+1)]+=1
            if other!=baseline:
                observed[m+"_changed_games"]+=1
                witnesses.setdefault(m+"_changed",seed)
                if flags[m][i]>flags["champion"][i]:
                    witnesses.setdefault(m+"_rescue",seed)
                    mechanisms[m+"_rescues"]+=1
                elif flags[m][i]<flags["champion"][i]:
                    mechanisms[m+"_regressions"]+=1
    for m in MODES[1:]:
        assert dict(changes[m])==block["changes"][m],(n,start,m,"changed cards")
        assert dict(fallback[m])==block["fallback"][m],(n,start,m,"fallbacks")
        assert mechanisms[m+"_rescues"]==block["against_champion"][m]["rescues"]
        assert mechanisms[m+"_regressions"]==block["against_champion"][m]["regressions"]
    for k in set(observed)|set(block["observed"]):
        if k in block["observed"]:
            assert observed[k]==block["observed"][k],(n,start,k,"observed")
    return {"experiment":"H502","players":n,"start":start,"games":300,
            "independent_replay":"PASS","mechanisms":dict(mechanisms),
            "witnesses":witnesses}


def skeptical():
    for original in blocks():
        validate(original)
        for name,mutator in (
            ("illegal winner byte",lambda b:b["flags_hex"].__setitem__(
                "champion","02"+b["flags_hex"]["champion"][2:])),
            ("corrupt wins",lambda b:b["wins"].__setitem__(
                "champion",b["wins"]["champion"]+1)),
            ("wrong paired probability",lambda b:b["against_champion"][
                "earliest_prerequisite"].__setitem__("paired_two_sided_p",-1)),
            ("wrong card tally",lambda b:b["changes"][
                "earliest_prerequisite"].__setitem__("total",999)),
        ):
            b=copy.deepcopy(original)
            mutator(b)
            try:validate(b)
            except (AssertionError,ValueError):pass
            else:raise AssertionError("H502 corruption escaped: "+name)
    print("H502_SKEPTICAL_COMPLETE all six original blocks and malicious mutations",flush=True)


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
        print("H502_PHYSICAL "+json.dumps(physical(block),sort_keys=True),flush=True)
