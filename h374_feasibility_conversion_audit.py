"""H374: independent seed-level H373 coordination-versus-physical-loss audit.

No live policy, no postdeal inference, and no new game trials. Reconstructs
crossed feasibility / actual-win outcomes from literal original-source flags.
The terminal feasibility oracle is explicitly NOT playable.
"""
from collections import defaultdict
import json
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H373_VERIFIED_ORIGINAL_RECORDS.json")
BASES = {4: 20373600000, 5: 20373610000, 6: 20373620000}
MODES = ("obsolete_only", "resource_reroute", "cert_two",
         "target_cert", "near_budget")


def unpack_flags(item):
    physical = bytes.fromhex(item["physical_flags_hex"])
    actual = bytes.fromhex(item["weak_actual_win_flags_hex"])
    assert len(physical) == len(actual) == 300
    assert set(physical) <= {0, 1} and set(actual) <= {0, 1}
    assert all(w <= f for f, w in zip(physical, actual))
    assert sum(physical) == item["physically_feasible_prefixes"]
    assert sum(actual) == item["weak_min_continuation_actual_wins"]
    return physical, actual


def read_archive(path=ARCHIVE):
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    assert raw["experiment"] == "H373"
    cohorts = defaultdict(list)
    for record in raw["raw_original_stdout_records"]:
        data = json.loads(record["stdout_json"])
        assert data["experiment"] == "H373" and data["count"] == 300
        n = data["players"]
        assert n in BASES
        start = data["start"]
        assert start in (BASES[n], BASES[n] + 10000)
        assert set(data["counts"]) == {"reference", *MODES}
        decoded = {key: unpack_flags(value)
                   for key, value in data["counts"].items()}
        cohorts[n].append((start, decoded))
    assert set(cohorts) == {4, 5, 6}
    for n in BASES:
        cohorts[n].sort(key=lambda item: item[0])
        assert [start for start, _ in cohorts[n]] == [
            BASES[n], BASES[n] + 10000]
    return cohorts


def dissect(base_feasible, base_actual, new_feasible, new_actual, seeds):
    assert len(base_feasible) == len(base_actual) == len(new_feasible) == len(new_actual) == len(seeds)
    out = defaultdict(int)
    witnesses = {}
    for bf, ba, nf, na, seed in zip(base_feasible, base_actual,
                                   new_feasible, new_actual, seeds):
        assert bf in (0, 1) and ba in (0, 1) and nf in (0, 1) and na in (0, 1)
        assert ba <= bf and na <= nf
        flags = {
            "reference_feasible": bf,
            "reference_actual": ba,
            "new_feasible": nf,
            "new_actual": na,
            "physical_rescues": nf and not bf,
            "physical_regressions": bf and not nf,
            "actual_rescues": na and not ba,
            "actual_regressions": ba and not na,
            "newly_feasible_and_converted": nf and not bf and na,
            "newly_feasible_but_not_converted": nf and not bf and not na,
            "actual_regression_but_still_feasible": ba and not na and nf,
            "actual_regression_now_physically_impossible": ba and not na and not nf,
            "both_feasible": bf and nf,
            "both_feasible_reference_actual": bf and nf and ba,
            "both_feasible_new_actual": bf and nf and na,
        }
        for key, condition in flags.items():
            if condition:
                out[key] += 1
                witnesses.setdefault(key, seed)
    for name in ("reference_feasible", "reference_actual", "new_feasible", "new_actual",
                 "physical_rescues", "physical_regressions", "actual_rescues",
                 "actual_regressions", "newly_feasible_and_converted",
                 "newly_feasible_but_not_converted",
                 "actual_regression_but_still_feasible",
                 "actual_regression_now_physically_impossible", "both_feasible",
                 "both_feasible_reference_actual", "both_feasible_new_actual"):
        out[name] += 0
    assert out["physical_rescues"] == (
        out["newly_feasible_and_converted"] +
        out["newly_feasible_but_not_converted"])
    assert out["actual_regressions"] == (
        out["actual_regression_but_still_feasible"] +
        out["actual_regression_now_physically_impossible"])
    assert out["new_actual"] - out["reference_actual"] == (
        out["actual_rescues"] - out["actual_regressions"])
    assert out["new_feasible"] - out["reference_feasible"] == (
        out["physical_rescues"] - out["physical_regressions"])
    assert out["both_feasible_reference_actual"] >= (
        out["both_feasible_new_actual"] - out["actual_rescues"])
    return {"counts": dict(sorted(out.items())),
            "first_original_deal_witnesses": dict(sorted(witnesses.items()))}


def audit(path=ARCHIVE):
    cohorts = read_archive(path)
    summary = {}
    for n in (4, 5, 6):
        rows = cohorts[n]
        seeds = [start + offset for start, _ in rows for offset in range(300)]
        flatten = lambda mode, which: bytes(
            value for _start, block in rows
            for value in block[mode][which])
        bf, ba = flatten("reference", 0), flatten("reference", 1)
        summary[str(n)] = {}
        for mode in MODES:
            nf, na = flatten(mode, 0), flatten(mode, 1)
            summary[str(n)][mode] = dissect(bf, ba, nf, na, seeds)
        assert (len(seeds), len(set(seeds))) == (600, 600)
    return {"experiment": "H374", "source": ARCHIVE.name,
            "scope": "1800 NONVIRGIN original H373 physical deals; no new games",
            "not_playable": "Postcut feasibility assumes omniscient future decisions; actual is H373 weak min-card continuation, NOT champion.",
            "results": summary}


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
