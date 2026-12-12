"""H547 exploratory decomposition of independently audited H543 first-row flags.

Post-hoc analysis, NOT a preregistered strategy comparison. The archived
first-row flags were already independently physically reconstructed in H544.
These source bits are not whole-game winners.
"""
import json
from collections import Counter
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H544_CAPTURED_H543_ORIGINAL_OPENINGS.json")
KEYS = ("through3","through4","fatal_needed")
MODES = ("champion","low_extinction")
STARTS = {4:(20412040000,20412041000),
          5:(20412050000,20412051000),
          6:(20412060000,20412061000)}

def flags(row, mode, metric):
    blob=bytes.fromhex(row["flags_hex"][mode][metric])
    assert len(blob)==row["games"]
    assert set(blob)<= {0,1}, (mode,metric)
    return tuple(blob)

def analyze_row(row):
    n,start,games=row["n"],row["start"],row["games"]
    assert n in STARTS and start in STARTS[n] and games==300
    assert row["original_decks"] and row["one_card_per_seat"] and row["opening_only"]
    controls={key: flags(row,"champion",key) for key in KEYS}
    safe={key:flags(row,"low_extinction",key) for key in KEYS}
    # Explicit zeros matter: Counter omits absent keys from dict(c).
    c=Counter({key:0 for key in (
        "fatal_prevented", "fatal_introduced",
        "prevented_and_candidate_through3", "prevented_and_candidate_through4",
        "prevented_but_both_miss_through3",
        "through3_rescues", "through3_regressions",
        "through4_rescues", "through4_regressions",
        "champion_through3", "champion_through4",
        "risk_through3", "risk_through4",
        "champion_fatal", "risk_fatal")})
    witness={}
    for i in range(games):
        get=lambda source,key:source[key][i]
        prevented = get(controls,"fatal_needed") and not get(safe,"fatal_needed")
        created = get(safe,"fatal_needed") and not get(controls,"fatal_needed")
        if prevented:
            c["fatal_prevented"]+=1
            if get(safe,"through3"):c["prevented_and_candidate_through3"]+=1
            if get(safe,"through4"):c["prevented_and_candidate_through4"]+=1
            if not get(safe,"through3") and not get(controls,"through3"):
                c["prevented_but_both_miss_through3"]+=1
                witness.setdefault("saved_but_both_miss_rank3",start+i)
        if created:c["fatal_introduced"]+=1
        for target in ("through3","through4"):
            a,b=get(safe,target),get(controls,target)
            if a and not b:c[target+"_rescues"]+=1
            if b and not a:c[target+"_regressions"]+=1
            c["champion_"+target]+=b
            c["risk_"+target]+=a
        c["champion_fatal"]+=get(controls,"fatal_needed")
        c["risk_fatal"]+=get(safe,"fatal_needed")
    return dict(players=n,start=start,games=games,stats=dict(c),
                witness_seeds=witness)

def summarize():
    archive=json.loads(ARCHIVE.read_text())
    assert archive["experiment"]=="H543"
    rows=[analyze_row(row) for row in archive["original_cohorts"]]
    assert sorted((r["players"],r["start"]) for r in rows)==sorted(
        (n,s) for n,ss in STARTS.items() for s in ss)
    combined={}
    for n in STARTS:
        c=Counter()
        for row in rows:
            if row["players"]==n:c.update(row["stats"])
        # Counter.update drops zero-valued keys, but zero is a measured outcome.
        combined[n]={key:c[key] for key in rows[0]["stats"]}
    # Source-verified, reproducible reference counts, not calculated assumptions.
    assert combined[4]["fatal_prevented"]==0
    assert combined[5]["fatal_prevented"]==5
    assert combined[6]["fatal_prevented"]==68
    assert combined[6]["fatal_introduced"]==14
    assert combined[6]["prevented_and_candidate_through3"]==7
    assert combined[6]["prevented_and_candidate_through4"]==2
    assert combined[6]["prevented_but_both_miss_through3"]==60
    return dict(experiment="H547",analysis="posthoc_verified_opening_stratification",
                not_full_game=True,per_cohort=rows,combined=combined)

if __name__=="__main__":
    print("H547_COMPLETE",json.dumps(summarize(),sort_keys=True))
