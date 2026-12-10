"""Independent archive verifier for H404 source cohorts (no policy imports).
Verifies original 600 games, same-planner prior-only ablation accounting.
"""
import json
from pathlib import Path
ARCHIVE=Path(__file__).with_name("H404_VERIFIED_LIKELIHOOD_ABLATION_RECORDS.json")
EXPECT={
20403400000:dict(silent_rescue=4,changed_fourth=10,
              silent_rescue_old_prior_planner_also_wins=4,
              old_prior_same_planner_vs_H216_rescues=4,
              both_exact=189,any_fallback=81,
              eligible_same_fourth=270,early_ended=20),
20403410000:dict(silent_rescue=3,changed_fourth=10,
              silent_rescue_old_prior_planner_also_wins=3,
              old_prior_same_planner_vs_H216_rescues=3,
              both_exact=186,any_fallback=80,
              eligible_same_fourth=266,early_ended=24)
}
def verify(d):
    assert d["source_run"]==48557246505
    assert d["original_already_consumed_five_development"] is True
    assert len(d["source_records"])==2
    seen=set()
    pool={}
    for row in d["source_records"]:
        r=row["source"]
        assert row["job_id"] in (149189900875,149189901006)
        assert r["start"] in EXPECT and r["start"] not in seen
        seen.add(r["start"])
        assert r["experiment"]=="H404" and r["games"]==300 and r["players"]==5
        assert r["prior_and_planner_separately_controlled"] is True
        assert r["no_new_virgin_holdouts"] is True
        assert r["original_flags_exactly_replayed"] is True
        c=r["counts"]
        assert c["all"]==300
        assert c["same_fourth"]==290
        assert c.get("posterior_only_planner_rescues",0)==0
        assert c.get("posterior_only_planner_regressions",0)==0
        assert c.get("silent_rescue_requires_new_prior_under_fixed_planner",0)==0
        for k,v in EXPECT[r["start"]].items(): assert c.get(k)==v
        assert c["same_fourth"]==c["eligible_same_fourth"]+c["early_ended"]
        assert c["eligible_same_fourth"]==c["both_exact"]+c["any_fallback"]
        for k,v in c.items(): pool[k]=pool.get(k,0)+v
        assert r["first_witnesses"]["silent_rescue"]==(
            20403400068 if r["start"]==20403400000 else 20403410076)
    assert seen==set(EXPECT)
    assert pool==d["pooled_counts"]
    assert pool["silent_rescue"]==7
    assert pool["silent_rescue_old_prior_planner_also_wins"]==7
    assert pool["old_prior_same_planner_vs_H216_rescues"]==7
    assert pool["both_exact"]==375
    assert pool["any_fallback"]==161
    return {k:pool[k] for k in ("all","silent_rescue",
         "silent_rescue_old_prior_planner_also_wins","both_exact","any_fallback")}
if __name__=="__main__":
    print("H406_INDEPENDENT_ABLATION_ARCHIVE_PASS",
          json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
