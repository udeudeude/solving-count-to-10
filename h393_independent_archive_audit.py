"""Independent skeptical original-source audit of FIVE/SIX H389 census.

Does not import H389 simulation code. Checks all original 40,000 per-seed
binary flags, source count partitions, original witness fields, and preregistered
4 cohorts. This is an opportunity measurement, not a victory audit.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ARCHIVE=ROOT/"H393_VERIFIED_H389_ORIGINAL_RECORDS.json"
EXPECTED={5:(20402700000,20402720000),
          6:(20402800000,20402820000)}
KEYS={"early_win":"early_wins",
      "near_tight_any":"near_tight_deals",
      "near_tight_without_strict":"near_tight_non_strict_deals",
      "strict_any":"strict_deals",
      "strict_changed":"changed_deals"}

def bits(text,n=10000):
    data=bytes.fromhex(text)
    assert len(data)==n and set(data)<=set((0,1)), "tampered/nonbinary flag array"
    return list(data)

def verify(archive):
    assert archive["experiment"]=="H393 independently verified H389 original source opportunity census"
    assert archive["untouched_championship_holdouts_consumed"] is False
    raw=archive["raw_original_source_records"]
    assert len(raw)==4
    blocks=archive["independent_blocks"]
    pooled=archive["independently_recomputed_pooled_20000_per_count"]
    actual={}
    for players,starts in EXPECTED.items():
        actual[players]={k:0 for k in KEYS}
        matched=sorted((r for r in raw if r["players"]==players),
                       key=lambda r:r["start"])
        assert [r["start"] for r in matched]==list(starts)
        summaries=blocks[str(players)] if str(players) in blocks else blocks[players]
        assert len(summaries)==2
        for row,summary in zip(matched,summaries):
            o=json.loads(row["stdout_json"])
            assert o["experiment"]=="H389" and o["games"]==10000
            assert o["start"]==row["start"]==summary["start"]
            assert o["players"]==players
            assert o["original_30_card_physical_deck_verified"] is True
            assert o["champion_identical_opening_audit"]==12
            f={k:bits(v) for k,v in o["binary_flags_hex"].items()}
            assert set(f)==set(KEYS)
            for name,source_name in KEYS.items():
                counted=sum(f[name])
                assert counted==o["stats"][source_name]
                assert counted==summary["flags_counts"][name]
                actual[players][name]+=counted
            for i in range(10000):
                assert f["strict_changed"][i] <= f["strict_any"][i]
                assert f["strict_any"][i] <= f["near_tight_any"][i]
                assert f["near_tight_without_strict"][i] == int(
                    f["near_tight_any"][i] and not f["strict_any"][i])
                assert not (f["early_win"][i] and f["strict_any"][i])
            assert o["stats"]==summary["source_stats"]
            assert o["first_witnesses"]==summary["first_witnesses"]
        published=pooled[str(players)] if str(players) in pooled else pooled[players]
        assert actual[players]==published
    assert actual[5]["strict_changed"]==213
    assert actual[6]["strict_changed"]==1
    assert actual[5]["near_tight_without_strict"]==5964
    assert actual[6]["near_tight_without_strict"]==2435
    return actual

if __name__=="__main__":
    print("H393_INDEPENDENT_ARCHIVE_PASS",
          json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
