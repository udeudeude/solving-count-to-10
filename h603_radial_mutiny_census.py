"""H603: post-hoc radius-conditioned winning counts in H597's fixed 57 cases.

NOT a new deal sample, NOT preregistered, NOT a legal playing policy.
Recompute exactly from independently reproduced H597-H598 original physical
per-row counts; highlight the observed maximum-distance 'mutiny' failure.
"""
import json
from collections import Counter
from math import comb, log2

SOURCE="H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json"
MIRROR="H598_VERIFIED_ORIGINAL_TERMINAL_RADIUS.json"
EXPECTED={"four":(12,296,93,30), "five":(15,400,67,15),
          "six":(30,1144,186,30)}


def compute():
    with open(SOURCE,encoding="utf-8") as f:
        source=json.load(f)
    with open(MIRROR,encoding="utf-8") as f:
        mirror=json.load(f)
    assert source["exhaustive_all_physical_final_row"]
    assert mirror["conclusion"]=="success" and mirror["no_h597_solver_imports"]
    result={}
    combined=Counter()
    every=[]
    for variant in ("four","five","six"):
        cases=source["results"][variant]["cases"]
        assert len(cases)==EXPECTED[variant][0]
        assert mirror["results"][variant]["verified"]==len(cases)
        radial=Counter()
        extreme_rows=0
        extreme_wins=0
        top_exceptions=[]
        for rec in cases:
            by_all={int(k):v for k,v in rec["all_joint_rows_by_distance"].items()}
            by_good={int(k):v for k,v in rec["winning_rows_by_distance"].items()}
            assert sum(by_all.values())==rec["legal_joint_rows"]
            assert sum(by_good.values())==rec["winning_joint_rows"]
            assert all(0<=by_good.get(k,0)<=v for k,v in by_all.items())
            assert by_all[0]==1 and by_good.get(0,0)==0
            if variant in ("five", "six"):
                # Each residual hand has either one or two distinct choices.
                # Thus the exact distance histogram is a binomial cube.
                movable=log2(rec["legal_joint_rows"])
                assert movable.is_integer()
                m=int(movable)
                assert all(by_all.get(k,0)==comb(m,k)
                           for k in range(m+1))
                assert all(k<=m for k in by_all)
            max_d=max(by_all)
            max_w=by_good.get(max_d,0)
            extreme_rows+=by_all[max_d]
            extreme_wins+=max_w
            if max_w: top_exceptions.append(rec["seed"])
            for d,v in by_all.items():
                radial[(d,"all")]+=v
                combined[(d,"all")]+=v
            for d,v in by_good.items():
                radial[(d,"good")]+=v
                combined[(d,"good")]+=v
            every.append(dict(players=rec["players"],seed=rec["seed"],
                              maximal_deviation=max_d,
                              extreme_available=by_all[max_d],
                              extreme_winners=max_w,
                              minimum_repair_distance=rec["min_distance"]))
        A=sum(v for (d,k),v in radial.items() if k=="all")
        W=sum(v for (d,k),v in radial.items() if k=="good")
        assert (len(cases),A,W,extreme_rows)==EXPECTED[variant]
        bins=[dict(changed_players=d,
                   possible=radial[(d,"all")],
                   winning=radial[(d,"good")],
                   fraction=radial[(d,"good")]/radial[(d,"all")])
              for d in sorted(d for d,k in radial if k=="all")]
        result[variant]=dict(cases=len(cases),legal_rows=A,
                             winning_rows=W,radial=bins,
                             all_movable_seats_changed_rows=extreme_rows,
                             all_movable_seats_changed_wins=extreme_wins,
                             exceptional_seeds=top_exceptions)
    pooled_A=sum(x["legal_rows"] for x in result.values())
    pooled_W=sum(x["winning_rows"] for x in result.values())
    result["all"]=dict(cases=len(every),legal_rows=pooled_A,
        winning_rows=pooled_W,
        maximal_deviation_rows=sum(x["all_movable_seats_changed_rows"]
                                   for x in result.values()),
        maximal_deviation_winners=sum(x["all_movable_seats_changed_wins"]
                                     for x in result.values()),
        radial=[dict(changed_players=d,possible=combined[(d,"all")],
                     winning=combined[(d,"good")],
                     fraction=combined[(d,"good")]/combined[(d,"all")])
                for d in sorted(d for d,k in combined if k=="all")],
        case_extremes=every)
    assert pooled_A==1840 and pooled_W==346
    assert result["all"]["maximal_deviation_rows"]==75
    # This is an observed property of these 57 *selected* cases, NOT an
    # immutable game law and NOT a predeclared effect hypothesis.
    assert result["all"]["maximal_deviation_winners"]==0
    return result


if __name__=="__main__":
    print("H603_POSTHOC_RADIAL_GEOMETRY "+
          json.dumps(compute(),sort_keys=True),flush=True)
