"""H411 independent source-archive verification: NO import of H410 algorithms.

Recalculate every paired statistic from original per-game winner bytes, check
both blocks per count, force the declared physical-game source run identity,
and deliberately reject tampered flags, counts and metadata.
"""
import json
from collections import Counter
from math import comb
from pathlib import Path

PATH=Path(__file__).with_name("H411_VERIFIED_H410_ORIGINAL_RECORDS.json")
STARTS={4:(20405300000,20405310000),
        5:(20405400000,20405410000),
        6:(20405500000,20405510000)}
CONTROL="champion"
CANDIDATES=("zero","dominance")

def paired(a,b):
    assert len(a)==len(b)==300
    rescue=sum(x==1 and y==0 for x,y in zip(a,b))
    regress=sum(x==0 and y==1 for x,y in zip(a,b))
    discord=rescue+regress
    numerator=2*sum(comb(discord,i) for i in range(min(rescue,regress)+1))
    probability=min(1.,numerator/(2**discord))
    delta=100*(rescue-regress)/300
    d=(rescue-regress)/300
    variance=((rescue+regress)/300-d*d)*300/299
    half=196*(max(0,variance)/300)**.5
    return dict(rescues=rescue,regressions=regress,delta_pp=delta,
                approx_half95_pp=half,exact_p_two_sided=probability)

def verify(data):
    assert data["source_run_id"]==48568029840
    assert data["source_head"]=="086f3ea6bf15129299ae66eb364f68d08a98e773"
    assert data["physical_game_source_replay_jobs"]==6
    assert data["independent_skeptical_test_job"] is True
    rows=data["records"]
    assert len(rows)==6
    assert len({r["job_id"] for r in rows})==6
    assert {(r["players"],r["start"]) for r in rows}=={
        (p,s) for p,starts in STARTS.items() for s in starts}
    output={}
    for players,starts in STARTS.items():
        matching=sorted((r for r in rows if r["players"]==players),
                        key=lambda x:x["start"])
        assert [r["start"] for r in matching]==list(starts)
        outcomes={name:[] for name in (CONTROL,*CANDIDATES)}
        changed=extra=zero=0
        for r in matching:
            assert (r["experiment"],r["games"],r["audited"],
                    r["independently_replayed_all"])==("H410",300,300,True)
            flags={}
            assert set(r["flags_hex"])==set(outcomes)
            for name,hextext in r["flags_hex"].items():
                assert len(hextext)==600
                bits=bytes.fromhex(hextext)
                assert len(bits)==300 and set(bits)<=set((0,1))
                assert sum(bits)==r["wins"][name]
                flags[name]=bits
                outcomes[name].extend(bits)
            for name in CANDIDATES:
                assert all(not old or flags[name][i] for i,old in enumerate(flags[CONTROL]))
                observed=paired(flags[name],flags[CONTROL])
                for key,val in observed.items():
                    assert abs(val-r["paired"][name][key])<1e-9,(players,key)
            expected=paired(flags["dominance"],flags["zero"])
            for key,val in expected.items():
                assert abs(val-r["dominance_vs_zero"][key])<1e-9
            assert all(not z or d for z,d in zip(flags["zero"],flags["dominance"]))
            stats=r["stats"]
            assert stats.get("dominance_changed_games",0)>=stats.get("zero_changed_games",0)
            assert stats.get("dominance_changed_seat_actions",0)>=stats.get("zero_changed_seat_actions",0)
            assert 0<=stats.get("dominance_only_actions",0)<=stats.get("dominance_changed_seat_actions",0)
            for first_seed in r["witnesses"].values():
                assert r["start"]<=first_seed<r["start"]+300
            changed+=stats.get("dominance_changed_games",0)
            zero+=stats.get("zero_changed_games",0)
            extra+=stats.get("dominance_only_actions",0)
        output[players]=dict(wins={name:sum(bits) for name,bits in outcomes.items()},
                             changed_dominance_deals=changed,
                             changed_zero_deals=zero,
                             extra_dominance_only_actions=extra,
                             pooled_paired={})
        # Our per-block paired helper uses 300; pooled 600 requires separate n.
        for name in CANDIDATES:
            a,b=outcomes[name],outcomes[CONTROL]
            rescues=sum(x and not y for x,y in zip(a,b))
            regress=sum(y and not x for x,y in zip(a,b))
            output[players]["pooled_paired"][name]=dict(
                rescues=rescues,regressions=regress,
                delta_pp=100*(rescues-regress)/600,
                exact_p_two_sided=min(1.,2*sum(comb(rescues+regress,i)
                    for i in range(min(rescues,regress)+1))/2**(rescues+regress)))
    return output

def audit():
    data=json.loads(PATH.read_text())
    result=verify(data)
    print("H411_INDEPENDENT_ARCHIVE_PASS "+json.dumps(result,sort_keys=True))
    return result

if __name__=="__main__":audit()
