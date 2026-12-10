"""H413 skeptical independent H412 case-ledger and H411 paired source audit."""
import json
from collections import Counter
from pathlib import Path
from h411_independent_h410_archive import verify as verify_h411

ROOT=Path(__file__).parent
PATH=ROOT/"H413_VERIFIED_H412_CAUSAL_RECORDS.json"
H411=ROOT/"H411_VERIFIED_H410_ORIGINAL_RECORDS.json"
STARTS={4:(20405300000,20405310000),5:(20405400000,20405410000),
        6:(20405500000,20405510000)}

def verify(data,source):
    assert data["source_run_id"]==48568738954
    assert data["source_head"]=="ca04f492f4b01500f620f695c2d9b6ed8a44b204"
    assert len(data["records"])==6
    assert len({r["job_id"] for r in data["records"]})==6
    assert {(r["players"],r["start"]) for r in data["records"]}=={
        (p,start) for p,starts in STARTS.items() for start in starts}
    verify_h411(source)
    matching={(r["players"],r["start"]):r for r in source["records"]}
    totals={}
    for p,starts in STARTS.items():
        all_cases=[]
        for start in starts:
            row=next(r for r in data["records"] if r["players"]==p and r["start"]==start)
            original=matching[p,start]
            assert row["experiment"]=="H412"
            assert row["games"]==300 and row["source_independent_replay"] is True
            assert row["stats"]["control_wins"]==original["wins"]["champion"]
            assert row["stats"]["dominance_wins"]==original["wins"]["dominance"]
            cases=row["changed_positions"]
            assert len(cases)==row["stats"]["changed_positions"]
            assert len(cases)==original["stats"].get("dominance_changed_games",0)
            assert len({c["seed"] for c in cases})==len(cases)
            f0=bytes.fromhex(original["flags_hex"]["champion"])
            f1=bytes.fromhex(original["flags_hex"]["dominance"])
            observed=Counter()
            first={}
            for c in cases:
                ix=c["seed"]-start
                assert 0<=ix<300
                assert (c["control_won"],c["dominance_won"])==(f0[ix],f1[ix])
                assert c["control_won"]==c["dominance_won"]
                assert 1<=c["changed_seats"]<=p
                assert 1<=c["joint_options"]<={4:4,5:32,6:64}[p]
                assert 0<=c["forced_old_winning"]<=c["forced_new_winning"]<=c["oracle_winning"]<=c["joint_options"]
                observed["changed_positions"]+=1
                if c["oracle_winning"]:
                    observed["oracle_possible"]+=1
                    first.setdefault("oracle_possible",c["seed"])
                else:
                    observed["oracle_impossible"]+=1
                    first.setdefault("oracle_impossible",c["seed"])
                if c["forced_new_winning"]:
                    observed["forced_guard_possible"]+=1
                    first.setdefault("forced_guard_possible",c["seed"])
                else:
                    observed["forced_guard_impossible"]+=1
                    first.setdefault("forced_guard_impossible",c["seed"])
                if c["forced_old_winning"]:
                    observed["old_action_compatible"]+=1
                    first.setdefault("old_action_compatible",c["seed"])
                if c["forced_new_winning"]>c["forced_old_winning"]:
                    observed["new_only_compatible"]+=1
                    first.setdefault("new_only_compatible",c["seed"])
                observed["additional_winning_assignments"]+=(
                    c["forced_new_winning"]-c["forced_old_winning"])
                all_cases.append(c)
            assert dict(observed)==row["stats"] | {
                "changed_positions":len(cases),
                "control_wins":row["stats"]["control_wins"],
                "dominance_wins":row["stats"]["dominance_wins"]}
            # Compare every claimed first witness with independently sorted cases.
            assert first==row["first_witnesses"]
        totals[p]=dict(changed=len(all_cases),
          already_winners=sum(c["control_won"] for c in all_cases),
          unchanged_losses=sum(not c["control_won"] for c in all_cases),
          physically_impossible=sum(not c["oracle_winning"] for c in all_cases),
          physically_possible_losing_positions=sum(
              not c["control_won"] and c["oracle_winning"]>0 for c in all_cases),
          winning_assignments_added=sum(
              c["forced_new_winning"]-c["forced_old_winning"] for c in all_cases))
    return totals

def audit():
    result=verify(json.loads(PATH.read_text()),json.loads(H411.read_text()))
    print("H413_INDEPENDENT_CAUSAL_ARCHIVE_PASS "+json.dumps(result,sort_keys=True))
    return result

if __name__=="__main__": audit()
