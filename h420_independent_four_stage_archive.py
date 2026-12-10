"""H420 independent H419 per-deal arithmetic and H417 source cross-archive audit.

Original H417 oracle after SIX and original H419 oracle after SIX must be
bit-for-bit identical on the same 600 physical development deals, although
they were independently replayed by distinct source workflows.
"""
import json
from collections import Counter
from pathlib import Path
from copy import deepcopy

from h418_independent_h417_archive import FILE as H418_FILE, verify as verify_h418
from h419_four_sixth_window import examine

FILE=Path(__file__).with_name("H420_VERIFIED_H419_ORIGINAL_RECORDS.json")
RUN_ID=48593217534
HEAD="296265e1fee13b2094fd596f19658cec1d90a5bd"
STARTS=(20405740000,20405741000)

def _flags(record):
    v={k:bytes.fromhex(value) for k,value in record["flags_hex"].items()}
    assert set(v)=={"champion","feasible_after_five","feasible_after_six","irreversible_at_six","early"}
    assert all(len(x)==300 and set(x).issubset({0,1}) for x in v.values())
    return v

def verify(data,crosscheck=None,physical_witness=True):
    if crosscheck is None: crosscheck=json.loads(H418_FILE.read_text())
    assert data["source_run_id"]==RUN_ID and data["source_commit"]==HEAD
    assert len(data["records"])==2
    assert {v["start"] for v in data["records"]}==set(STARTS)
    assert len({v["source_job_id"] for v in data["records"]})==2
    verified=verify_h418(crosscheck,False)
    assert verified[4]["games"]==600
    source={row["start"]:row for row in crosscheck["records"] if row["players"]==4}
    all_stats=Counter();radii=Counter()
    for d in data["records"]:
        assert d["players"]==4 and d["games"]==300
        assert d["experiment"]=="H419" and d["source_independently_replayed_all"] is True
        start=d["start"];flags=_flags(d)
        original=source[start]["winner_flags_hex"]
        assert flags["champion"]==bytes.fromhex(original["champion_win"])
        assert flags["feasible_after_six"]==bytes.fromhex(original["oracle_possible"])
        stats=Counter(games=300)
        for i in range(300):
            old,five,six,dead,early=(flags[k][i] for k in
                                    ("champion","feasible_after_five","feasible_after_six","irreversible_at_six","early"))
            assert old<=six<=five and early<=old
            assert dead==five-six
            stats["champion_wins"]+=old
            stats["oracle_possible_after_five"]+=five
            stats["oracle_possible_after_six"]+=six
            stats["preexisting_dead_after_five"]+=1-five
            stats["newly_irreversible_in_sixth_round"]+=dead
            stats["still_recoverable_after_six"]+=six-old
            stats["early_winners"]+=early
        assert dict(stats)==d["stats"]
        radius={int(k):v for k,v in d["critical_sixth_radii"].items()}
        assert radius and all(1<=k<=4 and v>0 for k,v in radius.items())
        assert sum(radius.values())==sum(flags["irreversible_at_six"])
        for name,w in d["first_witnesses"].items():
            ix=w["seed"]-start
            assert 0<=ix<300
            if name=="already_dead_at_five":assert not flags["feasible_after_five"][ix]
            elif name=="alive_after_six_loss":
                assert flags["feasible_after_six"][ix] and not flags["champion"][ix]
            else:
                assert name.startswith("critical_radius_") and flags["irreversible_at_six"][ix]
                assert w["min_sixth_row_switches"]==int(name.split("_")[-1])
            if physical_witness:
                assert json.loads(json.dumps(examine(w["seed"])))==w
        all_stats.update(stats);radii.update(radius)
    assert all_stats["champion_wins"]==464
    assert all_stats["oracle_possible_after_six"]==466
    return dict(champion=all_stats["champion_wins"],
        oracle_after_five=all_stats["oracle_possible_after_five"],
        oracle_after_six=all_stats["oracle_possible_after_six"],
        newly_irreversible_at_six=all_stats["newly_irreversible_in_sixth_round"],
        originally_dead_after_five=all_stats["preexisting_dead_after_five"],
        critical_radii=dict(radii))

def audit():
    d=verify(json.loads(FILE.read_text()))
    print("H420_INDEPENDENT_FOUR_STAGE_ARCHIVE_PASS "+json.dumps(d,sort_keys=True))
    return d

if __name__=="__main__": audit()
