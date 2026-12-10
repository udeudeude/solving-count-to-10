"""H375 independent byte-level original-source audit; never imports live policies.

Checks all literal 1,800 per-deal source pairs and 600-per-count archived
pooled results, independent exact discordant binomial p values, original
physical-possibility supersets, and postselection rescue conversions.
"""
import json
from math import comb, sqrt
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H375_VERIFIED_ORIGINAL_RECORDS.json")
BASES = {4: 20374600000, 5: 20374610000, 6: 20374620000}
OPENINGS = ("reference", "resource_reroute", "near_budget")
TAILS = ("min", "frontier", "owned")


def decode(hexstr):
    data = bytes.fromhex(hexstr)
    assert len(data) == 300 and set(data) <= {0, 1}
    return list(data)


def exact_p(r, l):
    n = r+l
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(r, l)+1)) / 2**n)


def pair(a, b):
    assert len(a) == len(b) and a
    r = sum(x == 1 and y == 0 for x, y in zip(a, b))
    l = sum(x == 0 and y == 1 for x, y in zip(a, b))
    n = len(a)
    return {
        "rescues": r,
        "regressions": l,
        "delta_pp": 100*(r-l)/n,
        "exact_p_two_sided": exact_p(r, l),
        "matched_95_halfwidth_pp":
            196 * sqrt((r+l)/n**2-(r-l)**2/n**3),
    }


def assert_pair(observed, derived):
    for key, v in derived.items():
        if key not in observed:
            continue  # source per-block did not pre-report 95% interval
        assert abs(observed[key] - v) < 1e-9, (key, observed[key], v)


def audit(path=ARCHIVE):
    data = json.loads(Path(path).read_text(encoding="utf8"))
    assert data["experiment"] == "H375"
    raw = [json.loads(item["stdout_json"])
           for item in data["raw_original_stdout_records"]]
    assert len(raw) == 6
    result = {}
    for n in (4, 5, 6):
        blocks = sorted((item for item in raw if item["players"] == n),
                        key=lambda x: x["start"])
        assert len(blocks) == 2
        assert [d["start"] for d in blocks] == [
            BASES[n], BASES[n] + 10000]
        assert all(d["count"] == 300 for d in blocks)
        all_champs = []
        all_arms = {o+"_"+t: [] for o in OPENINGS for t in TAILS}
        all_physical = {o: [] for o in OPENINGS}
        for d in blocks:
            champion = decode(d["qualified_champion"]["flags_hex"])
            assert sum(champion) == d["qualified_champion"]["wins"]
            all_champs.extend(champion)
            physical = {
                opening: decode(d["opening_physical_feasibility"][opening]["flags_hex"])
                for opening in OPENINGS
            }
            for opening, flags in physical.items():
                assert sum(flags) == d["opening_physical_feasibility"][opening]["possible"]
                all_physical[opening].extend(flags)
            for opening in OPENINGS:
                for tail in TAILS:
                    arm = opening + "_" + tail
                    row = d["strategies"][arm]
                    flags = decode(row["flags_hex"])
                    assert sum(flags) == row["actual_wins"]
                    assert all(w <= feasible for w, feasible in
                               zip(flags, physical[opening]))
                    assert_pair(row["paired_vs_champion"], pair(flags, champion))
                    assert_pair(row["paired_opening_vs_reference_same_tail"],
                                pair(flags, decode(
                                    d["strategies"]["reference_"+tail]["flags_hex"])))
                    all_arms[arm].extend(flags)
        pooled = data["independently_pooled"][str(n)]
        assert pooled["champion_wins"] == sum(all_champs)
        assert all(len(x) == 600 for x in [all_champs, *all_arms.values(),
                                          *all_physical.values()])
        for opening, flags in all_physical.items():
            assert sum(flags) == pooled["physical_possible"][opening]
        for arm, flags in all_arms.items():
            assert sum(flags) == pooled["arms"][arm]["wins"]
            assert_pair(pooled["arms"][arm]["vs_champion"],
                        pair(flags, all_champs))
            tail = arm.split("_")[-1]
            assert_pair(pooled["arms"][arm]["vs_reference_same_tail"],
                        pair(flags, all_arms["reference_"+tail]))
        for opening in OPENINGS:
            assert_pair(pooled["owned_vs_min"][opening],
                        pair(all_arms[opening+"_owned"],
                             all_arms[opening+"_min"]))
        for opening in OPENINGS[1:]:
            rescued = [i for i in range(600)
                       if all_physical[opening][i] and
                       not all_physical["reference"][i]]
            c = pooled["rescue_conversion"][opening]
            assert len(rescued) == c["newly_physical_feasible"]
            for tail in TAILS:
                assert sum(all_arms[opening+"_"+tail][i] for i in rescued) == (
                    c["actual_converted_by_terminal"][tail])
            refs = all_arms["reference_owned"]
            new = all_arms[opening+"_owned"]
            loss_feasible = sum(refs[i] and not new[i] and
                                all_physical[opening][i] for i in range(600))
            loss_impossible = sum(refs[i] and not new[i] and
                                  not all_physical[opening][i] for i in range(600))
            assert loss_feasible == c[
                "reference_owned_actual_wins_lost_while_new_still_feasible"]
            assert loss_impossible == c[
                "reference_owned_actual_wins_lost_and_new_impossible"]
        result[n] = {
            "champion": sum(all_champs),
            "best_candidate": max((sum(f), a) for a, f in all_arms.items()),
            "public_owner_reference": sum(all_arms["reference_owned"]),
        }
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True))
