"""H397 independently verify literal source-decode archive and paired results.

No import from strategies or simulator. Checks lossless bit packing, per-deal
nested logic, paired outcome flags and tamper behavior.
"""
from collections import Counter
from copy import deepcopy
from math import comb
from pathlib import Path
import json

ARCHIVE=Path(__file__).with_name("H397_VERIFIED_H391_H394_ORIGINAL_FLAGS.json")
EXPECTED={
 4:{"won_before_cut":2406,"window_forced":726,"window_changed":56,"window_novel_change":35,
    "strict_any":259,"strict_changed":22,"near_tight":4083,"window_impossible":14},
 5:{"won_before_cut":462,"window_forced":1736,"window_changed":846,"window_novel_change":628,
    "strict_any":392,"strict_changed":221,"near_tight":6387,"window_impossible":40},
 6:{"won_before_cut":18,"window_forced":685,"window_changed":1,"window_novel_change":0,
    "strict_any":50,"strict_changed":1,"near_tight":2489,"window_impossible":9},
}

def decode(data,n):
    raw=bytes.fromhex(data)
    assert len(raw)==(n+7)//8
    assert n%8==0 or raw[-1]<(1<<(n%8))
    return tuple((raw[i//8]>>(i%8))&1 for i in range(n))

def source_flags(data,n):
    raw=bytes.fromhex(data)
    assert len(raw)==n and set(raw)<=set((0,1))
    return tuple(raw)

def verify(d):
    assert d["experiment"].startswith("H397")
    assert len(d["h391"])==6 and len(d["h394"])==2
    totals={p:Counter() for p in (4,5,6)}
    blocks={p:set() for p in totals}
    for b in d["h391"]:
        p=b["players"]
        n=b["games"]
        assert p in totals and n==10000
        assert b["start"] not in blocks[p]
        blocks[p].add(b["start"])
        assert b["source_run_id"]==48526558051
        raw={k:decode(v,n) for k,v in b["bitpacked_lsb"].items()}
        assert len(raw)==8
        for k,v in raw.items():
            val=sum(v)
            assert b["verified_counts"][k]==val
            if k!="won_before_cut":
                assert b["original_counts"].get(k+"_deals",0)==val
            totals[p][k]+=val
        for i in range(n):
            assert not raw["window_novel_change"][i] or raw["window_changed"][i]
            assert not raw["window_changed"][i] or raw["window_forced"][i]
            assert not raw["strict_changed"][i] or raw["strict_any"][i]
            assert not raw["won_before_cut"][i] or not any(raw[k][i] for k in raw if k!="won_before_cut")
    for p in totals:
        assert len(blocks[p])==2
        assert dict(totals[p])==EXPECTED[p],(p,totals[p])
    totals2=Counter()
    starts=set()
    for b in d["h394"]:
        assert b["source_run_id"]==48526989320
        assert b["games"]==500 and b["start"] not in starts
        starts.add(b["start"])
        flags={k:source_flags(v,500) for k,v in b["flags_hex"].items()}
        assert set(flags)=={"H262","H384","H394"}
        for key,v in flags.items():totals2[key]+=sum(v)
        for a,c,s in zip(flags["H262"],flags["H384"],flags["H394"]):
            assert not a or s
            totals2["H384_rescues"]+=int(c and not a)
            totals2["H384_regressions"]+=int(a and not c)
            totals2["H394_rescues"]+=int(s and not a)
            totals2["H394_regressions"]+=int(a and not s)
            totals2["H394_vs_H384_disagree"]+=int(s!=c)
    # Counter preserves explicitly accumulated zero-valued diagnostic keys.
    # Verify them, rather than accidentally requiring them to be absent as a
    # plain-dict equality does. This is audit-only; no recorded flags change.
    assert totals2==Counter({"H262":770,"H384":786,"H394":786,
                     "H384_rescues":16,"H394_rescues":16,
                     "H384_regressions":0,"H394_regressions":0,
                     "H394_vs_H384_disagree":0}),totals2
    return {"h391":{p:dict(c) for p,c in totals.items()},"h394":dict(totals2)}

if __name__=="__main__":
    print("H397_INDEPENDENT_ARCHIVE_PASS",json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
