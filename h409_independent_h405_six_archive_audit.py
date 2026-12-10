"""Independent H405 source-byte original SIX game archive and tamper verifier."""
import json
from math import comb
from pathlib import Path
ARCHIVE=Path(__file__).with_name("H409_VERIFIED_H405_SIX_ORIGINAL_RECORDS.json")
WINS={
  20404700000:{"H196":64,"frontier":59,"min":59,"opposite":64,"owned":60},
  20404710000:{"H196":80,"frontier":69,"min":72,"opposite":77,"owned":74},
}
NAMES=("H196","frontier","min","opposite","owned")
PAIRED={"frontier":(0,16),"min":(2,15),"opposite":(0,3),"owned":(1,11)}
def bits(h,n):
    assert isinstance(h,str) and len(h)==n*2
    v=bytes.fromhex(h)
    assert len(v)==n and all(x in (0,1) for x in v)
    return v
def paired(a,b):
    assert len(a)==len(b)
    r=sum(bool(x) and not bool(y) for x,y in zip(a,b))
    g=sum(bool(y) and not bool(x) for x,y in zip(a,b))
    m=r+g
    p=min(1.,2*sum(comb(m,k) for k in range(min(r,g)+1))/2**m) if m else 1.
    return r,g,p
def verify(doc):
    assert doc["source_run"]==48557871290
    assert doc["source_head"]=="95582a2a6bac7ebc470ab1f4b55b3dff27210b0e"
    assert len(doc["cohorts"])==2
    total={k:bytearray() for k in NAMES}
    seen=set()
    all_capped=0
    for c in doc["cohorts"]:
        r=c["source_result"]
        seed=r["start"]
        assert seed in WINS and seed not in seen
        seen.add(seed)
        assert r["experiment"]=="H405" and r["players"]==6 and r["games"]==300
        assert r["true_physical_30_card_and_five_full_rounds"] is True
        assert r["all_original_complete_games_independently_replayed"] is True
        assert r["new_decisions_only_on_public_overcap_states"] is True
        assert r["original_H196_opening_unchanged"] is True
        assert set(r["flags_hex"])==set(NAMES)
        a={name:bits(r["flags_hex"][name],300) for name in NAMES}
        assert {name:sum(val) for name,val in a.items()}==WINS[seed]
        assert r["wins"]==WINS[seed]
        ncap=r["mechanism_counts"]["capped_prefixes"]
        assert ncap==(23 if seed==20404700000 else 26)
        all_capped+=ncap
        for name in NAMES:total[name].extend(a[name])
        for name in NAMES[1:]:
            stat=paired(a[name],a["H196"])
            src=r["paired_vs_H196"][name]
            own=c["independent_calculations"][name]
            for calc in (src,own):
                assert (calc["rescues"],calc["regressions"])==stat[:2]
                calc_p=calc["p_two_sided"] if "p_two_sided" in calc else calc["exact_p_two_sided"]
                assert abs(calc_p-stat[2])<1e-14
            assert stat[0]+stat[1]<=ncap
    assert seen==set(WINS) and all_capped==49
    expected={"H196":144,"frontier":128,"min":131,"opposite":141,"owned":134}
    assert {name:sum(val) for name,val in total.items()}==expected
    assert doc["independent_pooled"]["wins"]==expected
    for name in NAMES[1:]:
        r,g,p=paired(total[name],total["H196"])
        assert (r,g)==PAIRED[name]
        calc=doc["independent_pooled"]["paired_vs_H196"][name]
        assert (r,g)==(calc["rescues"],calc["regressions"])
        assert abs(p-calc["exact_p_two_sided"])<1e-14
    return {"original_six_games":600,"capped_original_prefixes":all_capped,
            "wins":expected,"paired":{k:paired(total[k],total["H196"]) for k in NAMES[1:]}}
if __name__=="__main__":
    print("H409_INDEPENDENT_SIX_SOURCE_PASS",
          json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
