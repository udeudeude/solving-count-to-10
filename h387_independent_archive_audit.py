"""Independent skeptical verification of original H385/H386 source archive.

No import of experiment modules. Recalculate all per-deal flags, complete
paired statistics, exact H384->H386 equivalence, and preregistered gate.
"""
import json
from math import comb, isclose
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ARCHIVE=ROOT/"H387_VERIFIED_H385_H386_ORIGINAL_RECORDS.json"
PRIOR=ROOT/"H384_VERIFIED_ORIGINAL_RECORDS.json"

def bits(hexstr,n):
    raw=bytes.fromhex(hexstr)
    assert len(raw)==n and set(raw)<=set((0,1)), "non-binary, wrong-length source flags"
    return list(raw)

def paired(a,b):
    assert len(a)==len(b) and len(a)>=2
    n=len(a)
    r=sum(x==1 and y==0 for x,y in zip(a,b))
    g=sum(x==0 and y==1 for x,y in zip(a,b))
    d=(r-g)/n
    v=((r+g)/n-d*d)*n/(n-1)
    m=r+g
    p=(min(1.,2*sum(comb(m,j) for j in range(min(r,g)+1))/2**m)
       if m else 1.)
    return dict(rescues=r,regressions=g,delta_pp=100*d,
                approx_half95_pp=196*max(0.,v/n)**0.5,
                exact_p_two_sided=p)

def equal_stats(reported,verified):
    for name,value in verified.items():
        assert name in reported, ("missing statistic",name)
        assert isclose(reported[name],value,rel_tol=1e-9,abs_tol=1e-12), (
            "discordant independently recomputed statistic",name,
            reported[name],value)

def verify(record,prior):
    assert record["experiment"]=="H387 independent source-record audit of H385/H386"
    assert record["untouched_championship_holdouts_consumed"] is False
    rows=record["source_stdout_records"]
    assert len(rows)==4
    h385=sorted((r for r in rows if r["experiment"]=="H385"),
                key=lambda x:x["start"])
    h386=sorted((r for r in rows if r["experiment"]=="H386"),
                key=lambda x:x["start"])
    assert [(x["start"],x["job_id"]) for x in h385]==[
        (20402500000,149046139254),(20402520000,149046139442)]
    assert [(x["start"],x["job_id"]) for x in h386]==[
        (20402400000,149059466445),(20402410000,149059466443)]
    all_flags={"H262":[],"H384_bayes":[],"H384_min_ablation":[]}
    for row,report in zip(h385,record["independent_h385_blocks"]):
        o=json.loads(row["stdout_json"])
        assert o["experiment"]=="H385" and o["start"]==row["start"]
        assert o["games"]==1500 and o["players"]==4
        assert o["all_original_physical_replays"] is True
        assert report["start"]==o["start"] and report["games"]==1500
        baseline=bits(o["qualified"]["flags_hex"],1500)
        assert sum(baseline)==o["qualified"]["wins"]==report["qualified_wins"]
        all_flags["H262"]+=baseline
        for name in ("H384_bayes","H384_min_ablation"):
            other=bits(o["policies"][name]["flags_hex"],1500)
            calculated=paired(other,baseline)
            assert sum(other)==o["policies"][name]["wins"]==report["policies"][name]["wins"]
            equal_stats(o["policies"][name]["paired_vs_H262"],calculated)
            equal_stats(report["policies"][name]["paired_vs_H262"],calculated)
            all_flags[name]+=other
        m=o["mechanism"]
        p=paired(bits(o["policies"]["H384_bayes"]["flags_hex"],1500),baseline)
        assert m["rescues_changed_first_six"]==p["rescues"]
        assert m.get("rescues_same_first_six",0)==0
        assert m.get("regressions_changed_first_six",0)==p["regressions"]==0
        assert m.get("regressions_same_first_six",0)==0
        assert m["certified_early_actions"]>=m["changed_first_six"]>=p["rescues"]
        assert report["mechanism"]==m
        assert report["first_witnesses"]==o["first_witnesses"]
        assert p["rescues"]>0
    pool=record["independent_h385_pooled"]
    assert pool["games"]==3000 and sum(all_flags["H262"])==pool["H262_wins"]
    assert pool["H262_wins"]==2330
    for name in ("H384_bayes","H384_min_ablation"):
        verify_stat=paired(all_flags[name],all_flags["H262"])
        assert sum(all_flags[name])==pool["policies"][name]["wins"]
        equal_stats(pool["policies"][name]["paired_vs_H262"],verify_stat)
    winner=paired(all_flags["H384_bayes"],all_flags["H262"])
    assert sum(all_flags["H384_bayes"])==2354
    assert (winner["rescues"],winner["regressions"])==(24,0)
    assert winner["exact_p_two_sided"]<0.0025
    old={o["start"]:o for o in
         (json.loads(x["stdout_json"]) for x in prior["original_source_stdout_records"])}
    assert set(old)=={20402400000,20402410000}
    historical={"H262_wins":0,"H384_wins":0,"different_first_six":0,
                "rescue_changed_first_six":0,
                "rescue_same_first_six":0,
                "regression_changed_first_six":0,
                "regression_same_first_six":0,
                "different_final_on_same_prefix":0}
    for row,summary in zip(h386,record["independent_h386_blocks"]):
        o=json.loads(row["stdout_json"])
        assert o["start"]==row["start"]==summary["start"] and o["games"]==300
        assert o["original_source_replayed"] is True
        f={k:bits(v,300) for k,v in o["binary_flags_hex"].items()}
        assert o["binary_flags_hex"]["H262"]==old[o["start"]]["qualified"]["flags_hex"]
        assert o["binary_flags_hex"]["H384"]==old[o["start"]]["policies"]["H384_bayes"]["flags_hex"]
        stats={
            "H262_wins":sum(f["H262"]),
            "H384_wins":sum(f["H384"]),
            "different_first_six":sum(f["different_first_six"]),
            "rescue_changed_first_six":sum(f["rescue_changed_first_six"]),
            "rescue_same_first_six":sum(f["rescue_same_first_six"]),
            "regression_changed_first_six":sum(f["regression_changed_first_six"]),
            "regression_same_first_six":sum(f["regression_same_first_six"]),
            "different_final_on_same_prefix":sum(f["different_final_on_same_prefix"]),
        }
        assert stats==summary["independent_counts"]
        for key,v in stats.items():
            assert o["stats"].get(key,0)==v
            historical[key]+=v
        for i in range(300):
            changed=f["different_first_six"][i]
            rescue=f["H384"][i] and not f["H262"][i]
            regression=f["H262"][i] and not f["H384"][i]
            assert f["rescue_changed_first_six"][i]==int(bool(rescue and changed))
            assert f["rescue_same_first_six"][i]==int(bool(rescue and not changed))
            assert f["regression_changed_first_six"][i]==int(bool(regression and changed))
            assert f["regression_same_first_six"][i]==int(bool(regression and not changed))
            assert not (changed and f["H262"][i])
    assert historical=={
        "H262_wins":476,"H384_wins":480,"different_first_six":24,
        "rescue_changed_first_six":4,"rescue_same_first_six":0,
        "regression_changed_first_six":0,
        "regression_same_first_six":0,
        "different_final_on_same_prefix":0}
    return {"H385":pool,"H386":historical}

if __name__=="__main__":
    result=verify(json.loads(ARCHIVE.read_text()),json.loads(PRIOR.read_text()))
    print("H387_INDEPENDENT_ARCHIVE_PASS",json.dumps(result,sort_keys=True))
