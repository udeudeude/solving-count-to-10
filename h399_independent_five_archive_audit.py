"""Independent byte-level audit of frozen H396/H398 original-deal stdout.

No imports from source strategies. This audit does not simulate games, which
were independently physically replayed on the six passing original jobs.
It recomputes statistics solely from their retained per-seed flags.
"""
import json
from pathlib import Path
from math import comb

ARCHIVE = Path(__file__).with_name("H399_VERIFIED_H396_H398_ORIGINAL_RECORDS.json")
EXPECTED = {
    20403400000: ("H396", {"H216":163,"H396_bayes":167,"H396_weak":69}),
    20403410000: ("H396", {"H216":163,"H396_bayes":172,"H396_weak":69}),
    20403600000: ("H398", {"H216":151,"H396_bayes":154,"H398_shadow":153}),
    20403610000: ("H398", {"H216":157,"H396_bayes":163,"H398_shadow":164}),
}

def decode(text, games):
    if not isinstance(text,str) or len(text)!=games*2:
        raise AssertionError("invalid original binary hex length")
    raw=bytes.fromhex(text)
    if len(raw)!=games or any(x not in (0,1) for x in raw):
        raise AssertionError("not one victory bit per original game")
    return raw

def paired(a,b):
    if len(a)!=len(b): raise AssertionError("mismatched original seeds")
    rescue=sum(x==1 and y==0 for x,y in zip(a,b))
    regress=sum(x==0 and y==1 for x,y in zip(a,b))
    n=rescue+regress
    p=(min(1.0,2*sum(comb(n,k) for k in range(min(rescue,regress)+1))
           /2**n) if n else 1.)
    return rescue,regress,p

def inspect(doc):
    assert doc["runs"]=={"H396":48544257149,"H398":48544574474}
    assert len(doc["cohorts"])==4
    pooled={"H396":{},"H398":{}}
    seen=set()
    for entry in doc["cohorts"]:
        start=entry["start"]
        assert start in EXPECTED and start not in seen
        seen.add(start)
        experiment,wins=EXPECTED[start]
        assert entry["experiment"]==experiment and entry["games"]==300
        assert entry["run_id"]==doc["runs"][experiment]
        assert entry["source_result"]["players"]==5
        assert entry["source_result"]["start"]==start
        assert entry["source_result"]["games"]==300
        assert entry["source_result"]["experiment"]==experiment
        if experiment=="H396":
            source=entry["source_result"]
            assert source["original_decks_and_six_full_rows_verified"]
            assert source["independent_full_game_physical_replay"]
            fields={"H216":source["baseline"]["flags_hex"]}
            fields.update({name:source["candidates"][name]["flags_hex"]
                           for name in ("H396_bayes","H396_weak")})
        else:
            source=entry["source_result"]
            assert source["verified_original_30_card_deck"]
            assert source["all_three_arms_independently_physically_replayed"]
            fields=source["flags_hex"]
        assert set(fields)==set(wins)
        arrays={name:decode(hexstr,300) for name,hexstr in fields.items()}
        assert {name:sum(v) for name,v in arrays.items()}==wins
        for name,v in arrays.items():
            pooled[experiment].setdefault(name,bytearray()).extend(v)
            if name=="H216":continue
            r,g,p=paired(v,arrays["H216"])
            recorded=entry["independent_stats"][name]
            assert (r,g)==(recorded["rescues"],recorded["regressions"])
            assert abs(p-recorded["exact_two_sided_p"])<1e-14
            source_cmp=(source["candidates"][name]["paired_vs_H216"]
                        if experiment=="H396" else source["comparison"][name])
            assert (r,g)==(source_cmp["rescues"],source_cmp["regressions"])
            assert abs(p-source_cmp["exact_p_two_sided"])<1e-14
        if experiment=="H398":
            r,g,p=paired(arrays["H398_shadow"],arrays["H396_bayes"])
            assert (r,g)==(source["shadow_vs_bayes"]["rescues"],
                          source["shadow_vs_bayes"]["regressions"])
            assert not any(old and not new for old,new in
                           zip(arrays["H216"],arrays["H398_shadow"]))
    assert seen==set(EXPECTED)
    assert len({s+i for s in seen for i in range(300)})==1200
    expected_pooled={
        "H396": {"H216":326,"H396_bayes":339,"H396_weak":138},
        "H398": {"H216":308,"H396_bayes":317,"H398_shadow":317},
    }
    report={}
    for exp,arms in pooled.items():
        assert {k:sum(v) for k,v in arms.items()}==expected_pooled[exp]
        assert all(len(v)==600 for v in arms.values())
        comp={k:paired(v,arms["H216"]) for k,v in arms.items() if k!="H216"}
        assert comp["H396_bayes"]==(
            (13,0,0.000244140625) if exp=="H396" else (11,2,0.0224609375))
        if exp=="H398":
            assert comp["H398_shadow"]==(9,0,0.00390625)
            assert paired(arms["H398_shadow"],arms["H396_bayes"])==(2,2,1.0)
        report[exp]={"wins":expected_pooled[exp],"paired":comp}
    return report

if __name__=="__main__":
    print("H399_INDEPENDENT_ARCHIVE_PASS",
          json.dumps(inspect(json.loads(ARCHIVE.read_text())),sort_keys=True))
