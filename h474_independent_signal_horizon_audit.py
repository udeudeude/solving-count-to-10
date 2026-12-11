"""H474 independent source/archive and physical mirror for H473 original 4/5/6.

Does not import H473 source, counters, swapping function or response model.
All hand reconstruction occurs strictly AFTER running each legal champion game.
"""
import argparse
import copy
import json
from collections import Counter
from pathlib import Path
from random import Random

from game import deal, play
from standard_champions import champion_standard

PATH=Path(__file__).with_name("H474_CAPTURED_H473_ORIGINAL_RECORDS.json")
RUN=48720307048
STARTS={4:(20408040000,20408041000),
        5:(20408050000,20408051000),
        6:(20408060000,20408061000)}
IDS={(4,20408040000):149764943944,(4,20408041000):149764943949,
     (5,20408050000):149764943965,(5,20408051000):149764943887,
     (6,20408060000):149764943890,(6,20408061000):149764943896}


def validate_archive(data):
    assert data["source_run_id"]==RUN
    assert data["source_commit"]=="176a2ac0d4ece09c0a9e62ebc390d92c33f980ac"
    assert data["all_seven_original_jobs_passed"] is True
    rows=data["blocks"]
    assert len(rows)==6
    assert [(r["players"],r["start"]) for r in rows]==sorted(IDS)
    for row in rows:
        n,st=row["players"],row["start"]
        assert row["source_job_id"]==IDS[(n,st)]
        assert st in STARTS[n] and row["games"]==300
        assert row["source_original_30_cards"] and row["one_card_per_active_seat"]
        assert row["complete_physical_independent_replay"]
        flags=bytes.fromhex(row["win_flags_hex"])
        assert len(flags)==300 and set(flags)<={0,1}
        assert sum(flags)==row["wins"]
        initial=(8,8,7,7) if n==4 else (30//n,)*n
        for name,step in (("early",len(initial[0:1])+(
                             {4:2,5:1,6:0}[n])),
                          ("late",{4:4,5:3,6:2}[n])):
            # Use independently derived response lengths below, do not
            # trust the source's phase-size declarations.
            actual_step=({4:3,5:2,6:1} if name=="early"
                         else {4:4,5:3,6:2})[n]
            expected=[s-actual_step-2 for s in initial]
            assert row["response_hand_sizes"][name]==expected
            z=row["counts"][name]
            assert z["games"]==300
            assert 0<=z.get("games_with_eligible_sender",0)<=300
            assert 0<=z.get("games_reaching_phase",0)<=300
            assert z.get("eligible_holding_ten_positions",0)<=z.get(
                "eligible_seat_positions",0)
            if n in (5,6) and name=="late":
                assert "champion_response_with_distinct_receiver" not in z
                assert "structurally_has_flexible_receiver" not in z
    return rows


def advance(t,vals):
    f={}
    for x in vals: f[x]=f.get(x,0)+1
    while t<=10 and f.get(t,0)==1: t+=1
    return t


def replay_and_recount(row):
    n,st=row["players"],row["start"]
    rounds={4:7,5:6,6:5}[n]
    sums={name:Counter() for name in ("early","late")}
    case={name:[] for name in ("early","late")}
    paired=[bytearray(),bytearray()]
    first_witness={name:[] for name in ("early","late")}
    for k in range(300):
        seed=st+k
        physical=deal(n,Random(seed))
        sizes=(8,8,7,7) if n==4 else (30//n,)*n
        assert tuple(map(len,physical))==sizes
        assert Counter(c for h in physical for c in h)==Counter(
            {c:3 for c in range(1,11)})
        win, public=play(physical,champion_standard(n),
                         Random(seed+10000000),trace=True,cards_per_turn=1)
        assert win==bool(bytes.fromhex(row["win_flags_hex"])[k])
        assert len(public)<=rounds and (win or len(public)==rounds)
        # Independent numeric physical replay, not the source's replay helper.
        remaining=[list(h) for h in physical]
        target=1
        for before,moves,after in public:
            assert before==target
            assert tuple(p for p,_c in moves)==tuple(range(n))
            target=advance(target,[v for _p,v in moves])
            assert after==target
            for p,v in moves:
                remaining[p].remove(v)
        assert (target>10)==win
        for kind,step in (("early",rounds-4),("late",rounds-3)):
            total=sums[kind]
            total["games"]+=1
            if len(public)<=step:
                paired[0 if kind=="early" else 1].append(0)
                continue
            total["games_reaching_phase"]+=1
            t=public[step][0]
            hands=[list(h) for h in physical]
            for _before,moves,_after in public[:step]:
                for p,v in moves:hands[p].remove(v)
            counts=0
            tens=0
            for sender,h in enumerate(hands):
                old=sorted(set(v for v in h if v<t))
                if len(old)<2:continue
                a,b=old[:2]
                counts+=1
                total["eligible_seat_positions"]+=1
                if 10 in h:
                    tens+=1
                    total["eligible_holding_ten_positions"]+=1
                paths=[]
                for order in ((a,b),(b,a)):
                    rest=[list(x) for x in hands]
                    at=t
                    states=[]
                    for choose in order:
                        moves=[(p,choose if p==sender else min(hand))
                               for p,hand in enumerate(rest)]
                        for p,v in moves:rest[p].remove(v)
                        at=advance(at,[v for _p,v in moves])
                        states.append(at)
                    paths.append((tuple(states),
                       tuple(tuple(sorted(x)) for x in rest)))
                assert paths[0]==paths[1],(n,seed,sender)
                (t1,t2),remain=paths[0]
                total["fixed_other_completes_two"]+=int(t1<=10)
                total["fixed_other_reaches_response"]+=int(t2<=10)
                other=[p for p in range(n) if p!=sender
                       and len(hands[p])-2>=2]
                if other:
                    total["structurally_has_flexible_receiver"]+=1
                if t2<=10 and other:
                    total["fixed_other_actionable_positions"]+=1
                if len(public)>step+2:
                    total["champion_reaches_response"]+=1
                    after=[list(x) for x in hands]
                    for _before,moves,_after in public[step:step+2]:
                        for p,v in moves:after[p].remove(v)
                    if any(len(set(after[p]))>=2 for p in other):
                        total["champion_response_with_distinct_receiver"]+=1
                if len(first_witness[kind])<3:
                    first_witness[kind].append({
                        "seed":seed,"seat":sender,"round":step+1,
                        "start_target":t,"obsolete_pair":[a,b],
                        "retains_ten":10 in remain[sender],
                        "fixed_other_targets":[t1,t2],
                        "receiver_seats_with_two_cards":other,
                        "baseline_reached_response":len(public)>step+2})
            paired[0 if kind=="early" else 1].append(int(counts>0))
            total["games_with_eligible_sender"]+=int(counts>0)
            total["games_with_eligible_ten_sender"]+=int(tens>0)
    for phase in ("early","late"):
        assert dict(sums[phase])==row["counts"][phase],(
             n,st,phase,dict(sums[phase]),row["counts"][phase])
        assert first_witness[phase]==row["witnesses"][phase]
    first,second=paired
    only_early=sum(a and not b for a,b in zip(first,second))
    only_late=sum(b and not a for a,b in zip(first,second))
    both=sum(a and b for a,b in zip(first,second))
    return {"players":n,"start":st,"games":300,
            "physically_replayed_games":300,
            "winner_flags_and_all_counts_match":True,
            "both":both,"early_only":only_early,"late_only":only_late,
            "neither":300-both-only_early-only_late}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,choices=(4,5,6))
    ap.add_argument("--start",type=int)
    ap.add_argument("--archive-only",action="store_true")
    args=ap.parse_args()
    doc=json.loads(PATH.read_text())
    blocks=validate_archive(doc)
    broken=copy.deepcopy(doc)
    broken["blocks"][0]["win_flags_hex"]="xx"
    try:validate_archive(broken)
    except ValueError:pass
    else:raise AssertionError("Archive invalid-hex tamper not detected")
    broken=copy.deepcopy(doc)
    broken["blocks"][2]["counts"]["late"]["games"]=301
    try:validate_archive(broken)
    except AssertionError:pass
    else:raise AssertionError("Archive invalid-count tamper not detected")
    print("H474_ARCHIVE_AND_TAMPER_PASS",flush=True)
    if args.archive_only:return
    matches=[b for b in blocks
             if b["players"]==args.players and b["start"]==args.start]
    assert len(matches)==1
    print("H474_INDEPENDENT_ORIGINAL_PASS "+
          json.dumps(replay_and_recount(matches[0]),sort_keys=True),
          flush=True)


if __name__=="__main__":
    main()
