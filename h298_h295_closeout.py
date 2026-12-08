"""H298: independent arithmetic reduction of FROZEN H295 job outputs.

Reads H295_COHORT_SUMMARIES.json captured verbatim from the six passing
H295_COMPLETE GitHub jobs. It does not pretend to have per-deal arrays.
The experiment itself remains reproducible by h295_posterior_repair.py.
"""
import json
from collections import Counter
from math import comb
from pathlib import Path

SEEDS={4:(2040950400,2040951400),
       5:(2040950500,2040951500),
       6:(2040950600,2040951600)}

def paired_exact_p(rescue, regression):
    n=rescue+regression
    return min(1.0,2*sum(comb(n,k) for k in
               range(min(rescue,regression)+1))/2**n) if n else 1.0

def analyze(data):
    cohorts=data["cohorts"]
    assert len(cohorts)==6
    report={}
    for n in (4,5,6):
        rows=sorted((r for r in cohorts if r["players"]==n),
                    key=lambda r:r["start"])
        assert len(rows)==2 and tuple(r["start"] for r in rows)==SEEDS[n]
        totals=Counter()
        for r in rows:
            assert r["games"]==300
            c=r["counts"]
            assert 0<=c["second_changed_vs_h292"]<=300
            for arm in ("champion","h186","h292","h295"):
                assert 0<=c[arm+"_wins"]<=300
            for b in ("champion","h186","h292"):
                rescue=c.get("rescue_vs_"+b,0)
                regression=c.get("regression_vs_"+b,0)
                assert c["h295_wins"]-c[b+"_wins"]==rescue-regression
                assert abs(paired_exact_p(rescue,regression)-r["paired_exact_p"][b])<1e-12
            assert c["h292_first_both"]==c["h295_first_both"]
            assert c["h292_first_unique_1"]==c["h295_first_unique_1"]
            totals.update(c)
        matches={}
        for b in ("champion","h186","h292"):
            rescue=totals["rescue_vs_"+b]
            regression=totals["regression_vs_"+b]
            matches[b]={"rescues":rescue,"regressions":regression,
                        "paired_p":paired_exact_p(rescue,regression),
                        "gain_per_600":rescue-regression}
        report[n]={"games":600,"wins":{a:totals[a+"_wins"] for a in
                    ("champion","h186","h292","h295")},
                   "second_changed":totals["second_changed_vs_h292"],
                   "matches":matches,
                   "first_both":{a:totals[a+"_first_both"] for a in
                    ("champion","h186","h292","h295")}}
    assert report[4]["wins"]=={"champion":480,"h186":443,"h292":453,"h295":451}
    assert report[5]["wins"]=={"champion":298,"h186":126,"h292":127,"h295":138}
    assert report[6]["wins"]=={"champion":161,"h186":59,"h292":61,"h295":59}
    assert report[5]["matches"]["h292"]["rescues"]==13
    assert report[5]["matches"]["h292"]["regressions"]==2
    assert report[5]["matches"]["h292"]["paired_p"]==0.00738525390625
    return report

if __name__=="__main__":
    data=json.loads(Path(__file__).with_name("H295_COHORT_SUMMARIES.json").read_text())
    print("H298_CLOSEOUT "+json.dumps(analyze(data),sort_keys=True))
