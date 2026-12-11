"""H504 independent original physical audit for H503 self-held multiplicity veto.

Re-deals and replays source original games with H453 independent physics,
not game.deal/play or H503.trial; checks public+private multiplicity
certificates AFTER independently reconstructing each champion prefix.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path

from h453_independent_h450_audit import independent_deal, independent_game
from h503_private_multiplicity_veto import BLOCKS,MODES,MultiplicityVeto
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H504_CAPTURED_H503_ORIGINAL_RECORDS.json")
SOURCE_RUN_ID=48793185858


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
    assert block["experiment"]=="H503" and block["games"]==300
    assert block["original_deal_replayed"] is True
    assert set(block["flags_hex"])==set(MODES)
    flags={}
    for mode in MODES:
        raw=block["flags_hex"][mode]
        assert len(raw)==600 and raw==raw.lower()
        flags[mode]=list(bytes.fromhex(raw))
        assert all(x in (0,1) for x in flags[mode])
        assert sum(flags[mode])==block["wins"][mode]
    for mode in MODES[1:]:
        a,b=flags[mode],flags["champion"]
        r=sum(x==1 and y==0 for x,y in zip(a,b))
        d=sum(x==0 and y==1 for x,y in zip(a,b))
        p=block["against_champion"][mode]
        assert d==0
        assert (r,d,r-d)==(p["rescues"],p["regressions"],p["net"])
        assert p["net"]==block["wins"][mode]-block["wins"]["champion"]
        assert abs(p["paired_two_sided_p"]-paired_p(r,d))<1e-14
        changes=block["changes"][mode]
        for prefix in ("seat_","round_","target_","prereq_","future_",
                       "owner_copies_","spent_obsolete_"):
            assert sum(v for k,v in changes.items()
                       if k.startswith(prefix))==changes.get("total",0)
        assert block["observed"].get(mode+"_changed_games",0)<=changes.get("total",0)
    return flags


def physical(block):
    flags=validate(block)
    n,start=block["players"],block["start"]
    changes={m:Counter() for m in MODES[1:]}
    fallback={m:Counter() for m in MODES[1:]}
    observed=Counter()
    mechanisms=Counter()
    witnesses={}
    for i in range(300):
        seed=start+i
        hands=independent_deal(n,seed)
        policies={"champion":champion_standard(n)}
        policies.update({m:MultiplicityVeto(n,m) for m in MODES[1:]})
        histories={}
        for m in MODES:
            won,rows=independent_game(hands,policies[m],seed)
            assert int(won)==flags[m][i],(n,seed,m,"wrong winner")
            histories[m]=rows
            if m!="champion":
                changes[m].update(policies[m].changes)
                fallback[m].update(policies[m].fallback)
        champ=histories["champion"]
        for m in MODES[1:]:
            cand=histories[m]
            first=policies[m].first_veto
            if first is None:
                assert cand==champ,(n,seed,m,"unjustified divergence")
                continue
            observed[m+"_veto_games"]+=1
            turn,seat,t,r,v,copies=first
            assert turn<len(champ) and turn<len(cand)
            assert cand[:turn]==champ[:turn],(n,seed,m,"pre-veto prefix mismatch")
            assert champ[turn][0]==t and t<=r<v
            assert champ[turn][1][seat][1]==v
            assert cand[turn][1][seat][1]!=v
            public=Counter(card for _,row,_ in champ[:turn] for _,card in row)
            residual=Counter(hands[seat])
            for _,row,_ in champ[:turn]:
                for s,card in row:
                    if s==seat:residual[card]-=1
            assert residual[r]==copies and 1<=copies<=3
            assert public[r]+residual[r]==3
            assert public[v]==2 and residual[v]>=1
            if m=="public_only":assert public[r]==2
            # Original champion chooses v when its only seat able to play r
            # is busy with v: no r counted this row; last v spent forever.
            assert champ[turn][2]<=r,(n,seed,m,"prerequisite unexpectedly counted")
            assert flags["champion"][i]==0,(n,seed,m,"baseline won despite fatal veto")
            mechanisms[m+"_provably_fatal_first_choices"]+=1
            mechanisms[m+"_privately_held_prerequisite_"+str(copies)]+=1
            mechanisms[m+"_first_veto_round_"+str(turn+1)]+=1
            if cand!=champ:
                observed[m+"_changed_games"]+=1
                witnesses.setdefault(m+"_changed",seed)
                if flags[m][i]>flags["champion"][i]:
                    mechanisms[m+"_rescues"]+=1
                    witnesses.setdefault(m+"_rescue",seed)
                elif flags[m][i]<flags["champion"][i]:
                    mechanisms[m+"_regressions"]+=1
    for m in MODES[1:]:
        assert dict(changes[m])==block["changes"][m],(n,start,m,"changed seats")
        assert dict(fallback[m])==block["fallback"][m],(n,start,m,"own fallbacks")
        assert mechanisms[m+"_rescues"]==block["against_champion"][m]["rescues"]
        assert mechanisms[m+"_regressions"]==block["against_champion"][m]["regressions"]
    for k in set(observed)|set(block["observed"]):
        if k in block["observed"]:
            assert observed[k]==block["observed"][k],(n,start,k,"observed")
    return {"experiment":"H504","players":n,"start":start,"games":300,
            "independent_replay":"PASS","mechanisms":dict(mechanisms),
            "witnesses":witnesses}


def skeptical():
    for original in blocks():
        validate(original)
        for name,mutate in (
            ("invalid winner byte",lambda b:b["flags_hex"].__setitem__(
                "champion","02"+b["flags_hex"]["champion"][2:])),
            ("wrong winner sum",lambda b:b["wins"].__setitem__(
                "champion",b["wins"]["champion"]+1)),
            ("false paired p",lambda b:b["against_champion"]["private_min"].__setitem__(
                "paired_two_sided_p",-1)),
            ("wrong changed-card count",lambda b:b["changes"]["private_min"].__setitem__(
                "total",999)),
        ):
            sample=copy.deepcopy(original);mutate(sample)
            try:validate(sample)
            except (AssertionError,ValueError):pass
            else:raise AssertionError("H504 corruption escaped: "+name)
    print("H504_SKEPTICAL_COMPLETE all six source blocks and corruptions",flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--audit-only",action="store_true")
    ap.add_argument("--players",type=int,choices=(4,5,6))
    ap.add_argument("--start",type=int)
    args=ap.parse_args()
    skeptical()
    if not args.audit_only:
        b=next(v for v in blocks() if v["players"]==args.players
               and v["start"]==args.start)
        print("H504_PHYSICAL "+json.dumps(physical(b),sort_keys=True),flush=True)
