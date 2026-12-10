"""H402 independently decode H400 original-game outcome bytes.

No import from H216/H396/H398 or source runner. Checks all source cohort
records and pooled exact conditional paired tests using stdlib alone.
"""
from pathlib import Path
from math import comb
import json

ARCHIVE=Path(__file__).with_name("H402_VERIFIED_H400_ORIGINAL_RECORDS.json")
STARTS={20404000000:(765,787,784),20404030000:(766,785,783)}
EXPECTED={"H216":1531,"H396_bayes":1572,"H398_shadow":1567}
NAMES=("H216","H396_bayes","H398_shadow")

def decoded(h,n):
    if not isinstance(h,str) or len(h)!=n*2:
        raise AssertionError("truncated or extended original byte stream")
    b=bytes.fromhex(h)
    if len(b)!=n or any(x not in (0,1) for x in b):
        raise AssertionError("invalid original binary 0/1 bytes")
    return b

def paired(a,b):
    assert len(a)==len(b)
    r=sum(x and not y for x,y in zip(a,b))
    g=sum(y and not x for x,y in zip(a,b))
    n=r+g
    p=min(1,2*sum(comb(n,k) for k in range(min(r,g)+1))/2**n) if n else 1.
    return r,g,p

def verify(data):
    assert data["source_run"]==48555840446
    assert data["source_commit"]=="43d2a8a823b974579b8dbd63e700eedb6a708472"
    assert len(data["cohorts"])==2
    assert set(data["source_job_ids"])=={149184799446,149184799336}
    pooled={k:bytearray() for k in NAMES}
    seen=set()
    for cohort in data["cohorts"]:
        row=cohort["source"]
        start=row["start"]
        assert start in STARTS and start not in seen
        seen.add(start)
        assert cohort["job_id"] in data["source_job_ids"]
        assert row["experiment"]=="H400" and row["players"]==5
        assert row["games"]==1500
        assert row["physical_deck_and_six_full_rows_checked"] is True
        assert row["all_arms_independently_physically_replayed"] is True
        assert set(row["flags_hex"])==set(NAMES)
        arrays={k:decoded(row["flags_hex"][k],1500) for k in NAMES}
        assert tuple(sum(arrays[k]) for k in NAMES)==STARTS[start]
        assert row["wins"]=={k:sum(arrays[k]) for k in NAMES}
        for k in NAMES: pooled[k].extend(arrays[k])
        for name in NAMES[1:]:
            r,g,p=paired(arrays[name],arrays["H216"])
            expected=cohort["independent_stats"][name]
            source=row["paired_vs_H216"][name]
            assert (r,g)==(source["rescues"],source["regressions"])
            assert (r,g)==(expected["rescues"],expected["regressions"])
            assert abs(p-source["exact_p_two_sided"])<1e-15
            assert abs(p-expected["exact_p_two_sided"])<1e-15
        r,g,p=paired(arrays["H398_shadow"],arrays["H396_bayes"])
        assert (r,g)==(row["H398_vs_H396"]["rescues"],
                      row["H398_vs_H396"]["regressions"])
        assert sum(x and not y for x,y in zip(arrays["H216"],arrays["H398_shadow"]))==0
        assert row["paired_vs_H216"]["H396_bayes"]["rescues"]>row["paired_vs_H216"]["H396_bayes"]["regressions"]
        assert row["paired_vs_H216"]["H398_shadow"]["rescues"]>0
    assert seen==set(STARTS)
    assert all(len(v)==3000 for v in pooled.values())
    assert {k:sum(v) for k,v in pooled.items()}==EXPECTED
    assert paired(pooled["H396_bayes"],pooled["H216"])==(53,12,2.786234342464335e-7)
    assert paired(pooled["H398_shadow"],pooled["H216"])==(36,0,2.9103830456733704e-11)
    assert paired(pooled["H398_shadow"],pooled["H396_bayes"])==(12,17,0.45825831964612007)
    for k in NAMES[1:]:
        result=data["independent_pooled"]["paired_vs_H216"][k]
        r,g,p=paired(pooled[k],pooled["H216"])
        assert (r,g)==(result["rescues"],result["regressions"])
        assert abs(p-result["exact_p_two_sided"])<1e-15
    return {"wins":EXPECTED,
            "H396":paired(pooled["H396_bayes"],pooled["H216"]),
            "H398":paired(pooled["H398_shadow"],pooled["H216"]),
            "shadow_vs_bayes":paired(pooled["H398_shadow"],pooled["H396_bayes"])}

if __name__=="__main__":
    print("H402_INDEPENDENT_ORIGINAL_ARCHIVE_PASS",
          json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
