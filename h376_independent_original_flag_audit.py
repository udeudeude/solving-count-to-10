"""Independent H376 audit. Does not import any live game strategy.

Re-decodes all 1,800 archived original-deal 0/1 flags from six successful
GitHub source logs; recomputes exact paired binomial probabilities from scratch.
"""
import json
from math import comb
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H376_VERIFIED_ORIGINAL_RECORDS.json")
BASES = {4: 20375600000, 5: 20375620000, 6: 20375640000}
MODES = ("cyclic", "static", "inverse", "stalled", "cover",
         "avoid_seen", "favor_seen")


def decode(hexstr):
    a = bytes.fromhex(hexstr)
    assert len(a) == 300 and set(a) <= {0,1}, "300 original binary deal flags"
    return list(a)


def exact_p(r, l):
    n = r+l
    return 1.0 if not n else min(1.0, 2 * sum(
        comb(n, i) for i in range(min(r,l)+1)) / 2**n)


def pair(a, b):
    assert len(a) == len(b) and a
    r = sum(x == 1 and y == 0 for x,y in zip(a,b))
    l = sum(x == 0 and y == 1 for x,y in zip(a,b))
    return dict(rescues=r, regressions=l, delta_pp=100*(r-l)/len(a),
                exact_p_two_sided=exact_p(r,l))


def verify_pair(archived, independent):
    assert archived.keys() == independent.keys()
    for k,v in independent.items():
        assert abs(archived[k]-v) < 1e-9, (k,archived[k],v)


def audit(path=ARCHIVE):
    source = json.loads(Path(path).read_text(encoding="utf8"))
    assert source["experiment"] == "H376"
    raw = source["raw_original_stdout_records"]
    assert len(raw) == 6
    records = [json.loads(a["stdout_json"]) for a in raw]
    assert all(a["experiment"] == "H376" and a["count"] == 300
               for a in records)
    result = {}
    for n in (4,5,6):
        blocks = sorted((d for d in records if d["players"] == n),
                        key=lambda d:d["start"])
        assert len(blocks) == 2
        assert [d["start"] for d in blocks] == [BASES[n],BASES[n]+10000]
        champion, feasible = [], []
        whole = {name: [] for name in MODES}
        for d in blocks:
            ch = decode(d["qualified_champion"]["flags_hex"])
            fe = decode(d["same_opening_omniscient_possible"]["flags_hex"])
            assert sum(ch) == d["qualified_champion"]["wins"]
            assert sum(fe) == d["same_opening_omniscient_possible"]["count"]
            champion.extend(ch)
            feasible.extend(fe)
            cy = decode(d["modes"]["cyclic"]["flags_hex"])
            assert set(d["modes"]) == set(MODES)
            for name in MODES:
                item=d["modes"][name]
                fl=decode(item["flags_hex"])
                assert sum(fl) == item["actual_wins"]
                assert all(a <= b for a,b in zip(fl,fe))
                verify_pair(item["paired_vs_cyclic"],pair(fl,cy))
                verify_pair(item["paired_vs_champion"],pair(fl,ch))
                assert 0 <= item["different_complete_traces_vs_cyclic"] <= 300
                whole[name].extend(fl)
        assert len(champion) == len(feasible) == 600
        assert all(len(f)==600 for f in whole.values())
        pooled=source["independently_pooled"][str(n)]
        assert pooled["champion_wins"] == sum(champion)
        assert pooled["same_opening_omniscient_possible"] == sum(feasible)
        assert set(pooled["mode_results"]) == set(MODES)
        for name in MODES:
            item=pooled["mode_results"][name]
            fl=whole[name]
            assert item["wins"] == sum(fl)
            assert item["different_complete_traces_vs_cyclic"] == sum(
                d["modes"][name]["different_complete_traces_vs_cyclic"]
                for d in blocks)
            verify_pair(item["paired_vs_cyclic"],
                        pair(fl, whole["cyclic"]))
            verify_pair(item["paired_vs_champion"],pair(fl,champion))
            verify_pair(item["paired_vs_favor_seen"],
                        pair(fl, whole["favor_seen"]))
        # Exact four-/six-player forced-last-card theorem: reversed cycle
        # is mathematically identical to cyclic on ALL possible original deals.
        if n in (4,6):
            assert whole["inverse"] == whole["cyclic"]
            assert pooled["mode_results"]["inverse"][
                "different_complete_traces_vs_cyclic"] == 0
        result[n] = dict(champion=sum(champion),
                         physical_feasible=sum(feasible),
                         cyclic=sum(whole["cyclic"]),
                         avoid_seen=sum(whole["avoid_seen"]),
                         favor_seen=sum(whole["favor_seen"]))
    return result


if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True))
