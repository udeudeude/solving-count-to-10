"""Independent no-policy-import archive and tamper verification H403 untouched FIVE.

Decode every original 0/1 winner byte, recompute exact paired discordance,
check both holdout cohorts, H398 guaranteed H216 pathwise no-regression,
and apply pre-frozen H403 two-candidate advancement/selection decision.
"""
import json
from pathlib import Path
from math import comb
ARCHIVE=Path(__file__).with_name("H407_VERIFIED_H403_VIRGIN_ORIGINAL_RECORDS.json")
STATS={
    20404400000:{"wins":(1526,1561,1560),"H396":(49,14),"H398":(34,0),"direct":(14,15),"changed":138},
    20404460000:{"wins":(1557,1587,1585),"H396":(48,18),"H398":(28,0),"direct":(18,20),"changed":110},
}
NAMES=("H216","H396_bayes","H398_shadow")
JOBS={149188031340,149188031306}
RUN=48556748691
SOURCE_COMMIT="2853b11178186b33fee69dc4863d64f14edd88ef"
def bits(raw,n):
    if not isinstance(raw,str) or len(raw)!=2*n:
        raise AssertionError("truncated or extra per-deal ORIGINAL flags")
    b=bytes.fromhex(raw)
    if len(b)!=n or any(c not in (0,1) for c in b):
        raise AssertionError("nonbinary physical-game source flags")
    return b

def paired(a,b):
    assert len(a)==len(b)
    r=sum(bool(x) and not bool(y) for x,y in zip(a,b))
    g=sum(bool(y) and not bool(x) for x,y in zip(a,b))
    m=r+g
    p=min(1.,2*sum(comb(m,k) for k in range(min(r,g)+1))/2**m) if m else 1.
    return (r,g,p)

def verify(doc):
    assert doc["source_run"]==RUN
    assert doc["source_head"]==SOURCE_COMMIT
    assert len(doc["source_cohorts"])==2
    all_bits={k:bytearray() for k in NAMES}
    seen=set()
    for row in doc["source_cohorts"]:
        rec=row["source_result"]
        seed=rec["start"]
        assert seed in STATS and seed not in seen
        seen.add(seed)
        assert row["source_job_id"] in JOBS
        assert row["source_job_id"]==(
            149188031340 if seed==20404400000 else 149188031306)
        assert rec["experiment"]=="H403" and rec["players"]==5
        assert rec["games"]==3000
        assert rec["untouched_championship_holdout"] is True
        assert rec["original_deck_and_six_full_rounds_checked"] is True
        assert rec["every_arm_independently_physically_replayed"] is True
        assert rec["unchanged_qualified_champion"]=="H216"
        assert set(rec["flags_hex"])==set(NAMES)
        data={name:bits(rec["flags_hex"][name],3000) for name in NAMES}
        assert tuple(sum(data[name]) for name in NAMES)==STATS[seed]["wins"]
        assert rec["wins"]=={name:sum(data[name]) for name in NAMES}
        assert rec["changed_fourth_deals"]==STATS[seed]["changed"]
        for name in NAMES:all_bits[name].extend(data[name])
        for name,key in (("H396_bayes","H396"),("H398_shadow","H398")):
            r,g,p=paired(data[name],data["H216"])
            assert (r,g)==STATS[seed][key]
            assert (r,g)==(rec["paired_vs_H216"][name]["rescues"],
                          rec["paired_vs_H216"][name]["regressions"])
            assert abs(p-rec["paired_vs_H216"][name]["exact_p_two_sided"])<1e-15
            x=row["independently_recomputed"][name]
            assert (r,g)==(x["rescues"],x["regressions"])
            assert abs(p-x["p_two_sided"])<1e-15
            assert r>g
        assert paired(data["H398_shadow"],data["H396_bayes"])[:2]==STATS[seed]["direct"]
        assert not any(old and not new for old,new in zip(data["H216"],data["H398_shadow"]))
    assert seen==set(STATS)
    assert all(len(b)==6000 for b in all_bits.values())
    wins={name:sum(all_bits[name]) for name in NAMES}
    assert wins=={"H216":3083,"H396_bayes":3148,"H398_shadow":3145}
    x=paired(all_bits["H396_bayes"],all_bits["H216"])
    y=paired(all_bits["H398_shadow"],all_bits["H216"])
    z=paired(all_bits["H398_shadow"],all_bits["H396_bayes"])
    assert x[:2]==(97,32) and abs(x[2]-8.4988796465131e-9)<1e-15
    assert y[:2]==(62,0) and abs(y[2]-4.336808689942018e-19)<1e-15
    assert z[:2]==(32,35) and abs(z[2]-0.8071946913670252)<1e-15
    for key,stat in (("H396_vs_H216",x),("H398_vs_H216",y),("H398_vs_H396",z)):
        rec=doc["independent_pooled"][key]
        assert rec["rescues"]==stat[0] and rec["regressions"]==stat[1]
        assert abs(rec["p_two_sided"]-stat[2])<1e-15
    assert doc["independent_pooled"]["wins"]==wins
    # Frozen 2-cohort exact p<.00125 promotion gate passed for both.
    eligible_h396=x[2]<.00125 and wins["H396_bayes"]>wins["H216"]
    eligible_h398=y[2]<.00125 and wins["H398_shadow"]>wins["H216"]
    assert eligible_h396 and eligible_h398
    # Predeclared rule: select H396 over H398 only if exceeds by >=.5pp
    # AND direct p<.01; their observed win advantage is just 3/6000.
    h396_over_shadow_pp=100*(wins["H396_bayes"]-wins["H398_shadow"])/6000
    select_h396=h396_over_shadow_pp>=.5 and z[2]<.01
    selected="H396_bayes" if select_h396 else "H398_shadow"
    assert selected=="H398_shadow"
    return dict(source_original_games=6000,wins=wins,
                H396_vs_H216=dict(rescues=x[0],regressions=x[1],p=x[2]),
                H398_vs_H216=dict(rescues=y[0],regressions=y[1],p=y[2]),
                H398_vs_H396=dict(rescues=z[0],regressions=z[1],p=z[2]),
                chosen_qualified_candidate=selected,
                original_seat_history_same_on_old_win_source_asserted=True)
if __name__=="__main__":
    print("H407_INDEPENDENT_H403_VIRGIN_HOLDOUT_PASS",
          json.dumps(verify(json.loads(ARCHIVE.read_text())),sort_keys=True))
