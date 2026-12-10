"""Standalone independent H392 FOUR original 6000-game championship holdout audit.

No imports from any championship simulator, policies, or their statistics.
Recomputes per-seed binary outcomes and exact paired statistics from archived
unaltered literal source-job stdout, independently of source implementation.
"""
import json
from math import comb,isclose
from pathlib import Path

ARCHIVE=Path(__file__).resolve().parent/"H392_VERIFIED_H388_HOLDOUT_ORIGINAL_RECORDS.json"
EXPECTED={20402600000:149078012191,20402650000:149078012182}

def bits(text,n):
    data=bytes.fromhex(text)
    assert len(data)==n and set(data)<=set((0,1)),("nonbinary/length",len(data),n)
    return tuple(data)

def compare(candidate,baseline):
    assert len(candidate)==len(baseline) and len(candidate)>=2
    n=len(candidate)
    r=sum(x==1 and y==0 for x,y in zip(candidate,baseline))
    g=sum(x==0 and y==1 for x,y in zip(candidate,baseline))
    d=(r-g)/n
    var=((r+g)/n-d*d)*n/(n-1)
    m=r+g
    p=(min(1.,2*sum(comb(m,j) for j in range(min(r,g)+1))/2**m)
       if m else 1.)
    return dict(rescues=r,regressions=g,delta_pp=100*d,
                approx_half95_pp=196*max(0.,var/n)**.5,
                exact_p_two_sided=p)

def same(a,b):
    for k,v in b.items():
        assert k in a and isclose(a[k],v,rel_tol=1e-9,abs_tol=1e-12),(
            "different independent statistic",k,a.get(k),v)

def verify(archive):
    assert archive["experiment"]=="H392 frozen original FOUR H388 championship independent archive"
    assert archive["source_skeptic_and_both_3000_physical_jobs"]=="success"
    assert archive["holdout_is_untouched_relative_to_H384_H385_and_not_tuned_after_freeze"] is True
    originals=archive["original_raw_job_records"]
    assert len(originals)==2
    assert {a["start"]:a["job_id"] for a in originals}==EXPECTED
    summaries=archive["independent_h388_blocks"]
    assert len(summaries)==2
    all_old=[]
    all_new=[]
    for record in originals:
        o=json.loads(record["stdout_json"])
        assert o["start"]==record["start"] and o["games"]==3000 and o["players"]==4
        assert o["experiment"]=="H388"
        assert o["original_deck_and_seven_full_rounds_verified"] is True
        assert o["all_original_physical_games_independently_replayed"] is True
        assert o["holdout_status"].startswith("FROZEN")
        old=bits(o["qualified"]["flags_hex"],3000)
        new=bits(o["candidate"]["flags_hex"],3000)
        assert sum(old)==o["qualified"]["wins"]
        assert sum(new)==o["candidate"]["wins"]
        p=compare(new,old)
        same(o["candidate"]["paired_vs_H262"],p)
        m=o["mechanism"]
        assert m.get("rescues_changed_prefix",0)+m.get("rescues_same_prefix",0)==p["rescues"]
        assert m.get("regressions_changed_prefix",0)+m.get("regressions_same_prefix",0)==p["regressions"]
        assert m.get("first_six_changed",0)>=m.get("rescues_changed_prefix",0)
        assert m.get("rescues_same_prefix",0)==0
        assert m.get("regressions_same_prefix",0)==0
        assert m.get("different_final_on_same_prefix",0)==0
        summary=next(s for s in summaries if s["start"]==o["start"])
        assert summary["job_id"]==record["job_id"]
        assert summary["H262_wins"]==sum(old)
        assert summary["H384_wins"]==sum(new)
        assert summary["mechanism"]==m
        assert summary["first_witnesses"]==o["first_witnesses"]
        same(summary["independent_paired"],p)
        assert p["rescues"]>p["regressions"]==0
        all_old.extend(old)
        all_new.extend(new)
    total=archive["independent_pooled_6000"]
    assert len(all_old)==len(all_new)==6000
    assert sum(all_old)==total["H262_wins"]==4604
    assert sum(all_new)==total["H384_wins"]==4673
    result=compare(all_new,all_old)
    same(total["paired_vs_H262"],result)
    assert (result["rescues"],result["regressions"])==(69,0)
    assert result["exact_p_two_sided"]<0.0025
    assert archive["preregistered_advancement"] is True
    return {"games":6000,"old_wins":sum(all_old),"candidate_wins":sum(all_new),
            "independent_paired":result}

if __name__=="__main__":
    print("H392_HOLDOUT_INDEPENDENT_AUDIT_PASS",
          json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
