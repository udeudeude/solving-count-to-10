"""H549 retrospective original SIX full-game survival-to-victory decomposition.

Compares H546 and H196 on exact matched development originals, using the
independent physical engine from H548 and literal H546 source winner bits.
This EXPLORATORY analysis is not a new frozen strategy trial or virgin holdout.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from h548_independent_h546_physical_audit import (
    ARCHIVE, STARTS, N, physical_mirror, binary
)


def first_publicly_irreparable_round(history):
    """Earliest time all three cards of an uncounted rank have been played."""
    public = Counter()
    for j, (_before, row, target) in enumerate(history, 1):
        public.update(value for seat, value in row)
        if target <= 10 and any(public[k] == 3 for k in range(target,11)):
            return j
    return None


def opening_category(champion, challenger):
    cd = first_publicly_irreparable_round(champion) == 1
    nd = first_publicly_irreparable_round(challenger) == 1
    if cd and not nd:
        return "avoided_first_row_death"
    if nd and not cd:
        return "introduced_first_row_death"
    if cd:
        return "both_first_row_dead"
    return "both_first_row_alive"


def analyze(start, games=N):
    a=json.loads(ARCHIVE.read_text())
    assert a["experiment"] == "H546"
    assert start in STARTS and 1 <= games <= N
    row=next(r for r in a["original_cohorts"] if r["start"]==start)
    baseline=binary(row,"H196")
    candidate=binary(row,"H546")
    stats=Counter()
    stages={mode:Counter() for mode in ("H196","H546")}
    groups={key:Counter() for key in (
        "avoided_first_row_death","introduced_first_row_death",
        "both_first_row_dead","both_first_row_alive"
    )}
    samples={}
    for i in range(games):
        seed=start+i
        aw,ah=physical_mirror(seed,"H196")
        bw,bh=physical_mirror(seed,"H546")
        assert aw==baseline[i] and bw==candidate[i], (seed,aw,bw,baseline[i],candidate[i])
        category=opening_category(ah,bh)
        groups[category]["games"]+=1
        groups[category]["champion_win"]+=aw
        groups[category]["candidate_win"]+=bw
        groups[category]["rescues"]+=int(bw and not aw)
        groups[category]["regressions"]+=int(aw and not bw)
        samples.setdefault(category,seed)
        if bw and not aw:samples.setdefault("rescue",seed)
        if aw and not bw:samples.setdefault("regression",seed)
        for mode,won,hist in (("H196",aw,ah),("H546",bw,bh)):
            fatal=first_publicly_irreparable_round(hist)
            if fatal is not None:
                assert not won, (seed,mode,"fatal-but-won")
                stages[mode]["fatal_round_"+str(fatal)]+=1
            elif won:
                stages[mode]["won"]+=1
            else:
                stages[mode]["no_public_death_but_lost"]+=1
            # Numeric progress at each simultaneous row, including zero
            # improvement, from publicly attributable unique values only.
            for j,(_,_,target) in enumerate(hist,1):
                stages[mode]["round_"+str(j)+"_target_total"]+=target
                stages[mode]["round_"+str(j)+"_seen"]+=1
        stats["games"]+=1
    for mode,key in (("H196","champion_win"),("H546","candidate_win")):
        assert sum(groups[g][key] for g in groups)==sum(
            baseline[:games] if mode=="H196" else candidate[:games])
        assert sum(stages[mode][k] for k in stages[mode] if
                   k.startswith("fatal_round_") or k in ("won","no_public_death_but_lost")) == games
    if games==N:
        assert stages["H196"]["fatal_round_1"]==row["stats"]["H196_first_row_fatal"]
        assert stages["H546"]["fatal_round_1"]==row["stats"]["H546_first_row_fatal"]
    return {"experiment":"H549","start":start,"games":games,
            "development_posthoc":True,"not_new_original_deals":True,
            "matched_opening_groups":{k:dict(v) for k,v in groups.items()},
            "first_irreparable_rounds":{k:dict(v) for k,v in stages.items()},
            "first_witness_seeds":samples,
            "source_full_game_winner_bits_replayed":True,
            "no_virgin_championship_holdouts_used":True}


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,choices=STARTS,required=True)
    p.add_argument("--games",type=int,default=N)
    args=p.parse_args()
    print("H549_COMPLETE",json.dumps(analyze(args.start,args.games),sort_keys=True),flush=True)
