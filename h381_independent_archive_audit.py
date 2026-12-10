"""H381 independent archive verifier; imports no playing strategy or H381 policy.

Reads the literal frozen source output from both already-successful physical
replay jobs. Independently recomputes 500 per-deal classifications, original
wins, matched binary comparisons, and claims in the pooled record.
"""
import json
from math import comb
from pathlib import Path

SOURCE = Path(__file__).with_name("H381_VERIFIED_ORIGINAL_RECORDS.json")
STARTS = (1512600000, 1513600000)
MODES = ("obsolete_only", "resource_reroute")
REASONS = ("already_won", "extinct", "capped", "eligible")


def decode(item):
    data = bytes.fromhex(item["flags_hex"])
    assert len(data) == 250, ("physical cohort length", len(data))
    assert set(data) <= {0, 1}, "nonbinary original win/classification flag"
    assert sum(data) == item.get("wins", item.get("count"))
    return data


def paired(a, b):
    assert len(a) == len(b) == 500
    a_only = sum(x and not y for x, y in zip(a, b))
    b_only = sum(y and not x for x, y in zip(a, b))
    both = sum(x and y for x, y in zip(a, b))
    n = a_only + b_only
    probability = (min(1.0, 2 * sum(comb(n, i) for i in
                   range(min(a_only, b_only) + 1)) / (2 ** n))
                   if n else 1.0)
    return dict(a_only=a_only, b_only=b_only, both=both,
                neither=len(a)-a_only-b_only-both,
                delta_pp=100 * (a_only-b_only) / len(a),
                exact_p_two_sided=probability)


def same(actual, expected):
    if isinstance(expected, dict):
        assert set(actual) == set(expected), (set(actual), set(expected))
        for k in expected:
            same(actual[k], expected[k])
    elif isinstance(expected, list):
        assert len(actual) == len(expected)
        for a, b in zip(actual, expected):
            same(a, b)
    elif isinstance(expected, (float, int)) and not isinstance(expected, bool):
        assert isinstance(actual, (int, float))
        assert abs(actual-expected) < 1e-10, (actual, expected)
    else:
        assert actual == expected, (actual, expected)


def audit(path=SOURCE):
    obj = json.loads(Path(path).read_text(encoding="utf8"))
    assert obj["experiment"] == "H381"
    assert obj["historical_H222_cohorts_only"]
    assert obj["virgin_holdouts_consumed"] is False
    raw = obj["raw_original_stdout_records"]
    assert len(raw) == 2
    sources = [json.loads(s["stdout_json"]) for s in raw]
    assert tuple(s["start"] for s in sources) == STARTS
    assert tuple(x["start"] for x in raw) == STARTS
    assert len({x["job_id"] for x in raw}) == 2
    for s in sources:
        assert s["experiment"] == "H381"
        assert s["count"] == 250
        assert s["all_original_complete_games_physically_replayed"] is True
        assert set(s["true_wins"]) == {"H196", *MODES}
        for m in ("H196", *MODES):
            decode(s["true_wins"][m])
        assert set(s["classification"]) == set(MODES)
        for m in MODES:
            c = s["classification"][m]
            assert set(c) == {*REASONS, "physical_possible"}
            choices = [decode(c[k]) for k in REASONS]
            physically = decode(c["physical_possible"])
            wins = decode(s["true_wins"][m])
            for i in range(250):
                assert sum(cases[i] for cases in choices) == 1
                assert not wins[i] or physically[i]
                assert not choices[1][i] or not physically[i]
                assert not choices[0][i] or physically[i]
            # Recalculate the source's own matched champion results.
            champ = decode(s["true_wins"]["H196"])
            r = sum(x and not y for x,y in zip(wins,champ))
            l = sum(y and not x for x,y in zip(wins,champ))
            n = r+l
            p = (min(1.0,2*sum(comb(n,j) for j in range(min(r,l)+1))
                       /(2**n)) if n else 1.0)
            same(s["paired_vs_champion"][m],
                 dict(rescues=r,regressions=l,delta_pp=100*(r-l)/250,
                      exact_p_two_sided=p))
    def get(mode, field):
        return b"".join(decode(s["true_wins"][mode] if field == "win"
                   else s["classification"][mode][field]) for s in sources)
    expected = dict(wins={}, modes={}, cross_policy={})
    for mode in ("H196", *MODES):
        expected["wins"][mode] = {
            "total":sum(get(mode,"win")),
            "blocks":[s["true_wins"][mode]["wins"] for s in sources]}
    assert [expected["wins"][k]["total"] for k in ("H196", *MODES)] == [106,114,111], "historical H222 mismatch"
    for mode in MODES:
        W, P = get(mode,"win"), get(mode,"physical_possible")
        per_reason = {}
        for k in REASONS:
            F = get(mode,k)
            ix = F.find(b"\x01")
            seed = None if ix < 0 else sources[ix//250]["start"]+ix%250
            per_reason[k] = {
                "count":sum(F),
                "physical_possible":sum(x*y for x,y in zip(F,P)),
                "actual_wins":sum(x*y for x,y in zip(F,W)),
                "first_seed":seed}
        name = lambda what: str((mode,what))
        expected["modes"][mode] = {
            "reasons":per_reason,
            "physical_possible":sum(P),
            "win_vs_H196":paired(W,get("H196","win")),
            "cap_worlds_max":max(s["detailed_counts"][name("cap_worlds_max")]
                                 for s in sources),
            "cap_worlds_sum":sum(s["detailed_counts"][name("cap_worlds_sum")]
                                 for s in sources)}
        assert per_reason["extinct"]["physical_possible"] == 0
        assert sum(d["count"] for d in per_reason.values()) == 500
    for k in (*REASONS,"physical_possible"):
        expected["cross_policy"][k] = paired(
            get("resource_reroute",k),get("obsolete_only",k))
    expected["cross_policy"]["actual_wins"] = paired(
        get("resource_reroute","win"),get("obsolete_only","win"))
    labels = ("extinct", "alive_but_infeasible", "physically_possible")
    transitions = {
        a:{b:dict(count=0,first_seed=None,obsolete_wins=0,reroute_wins=0)
           for b in labels} for a in labels}
    old_e, old_p = get("obsolete_only","extinct"), get("obsolete_only","physical_possible")
    new_e, new_p = get("resource_reroute","extinct"), get("resource_reroute","physical_possible")
    old_w, new_w = get("obsolete_only","win"),get("resource_reroute","win")
    for i in range(500):
        a = "extinct" if old_e[i] else (
            "physically_possible" if old_p[i] else "alive_but_infeasible")
        b = "extinct" if new_e[i] else (
            "physically_possible" if new_p[i] else "alive_but_infeasible")
        cell=transitions[a][b]
        cell["count"]+=1
        if cell["first_seed"] is None:
            cell["first_seed"]=sources[i//250]["start"]+i%250
        cell["obsolete_wins"]+=old_w[i]
        cell["reroute_wins"]+=new_w[i]
    assert sum(x["count"] for row in transitions.values() for x in row.values())==500
    expected["physical_status_transition_obsolete_to_reroute"]=transitions
    same(obj["independently_pooled"], expected)
    return {
        "wins":{k:v["total"] for k,v in expected["wins"].items()},
        "extinct":{m:expected["modes"][m]["reasons"]["extinct"]["count"]
                   for m in MODES},
        "capped":{m:expected["modes"][m]["reasons"]["capped"]["count"]
                  for m in MODES},
        "physically_possible":{m:expected["modes"][m]["physical_possible"]
                               for m in MODES}}


if __name__ == "__main__":
    print(json.dumps(audit(),sort_keys=True))
