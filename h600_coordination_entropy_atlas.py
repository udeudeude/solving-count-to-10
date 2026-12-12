"""H600: reproducible all-4/5/6 exact joint-choice volume analysis.

A SECONDARY ANALYSIS of previously frozen and independently verified H597
original-physical source cases, NOT a new sample nor a playable policy.
The H598 second-source check validates the 57 original feasibility cases.
"""
import json
from collections import Counter
from math import log2

SOURCE = "H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json"
MIRROR = "H598_VERIFIED_ORIGINAL_TERMINAL_RADIUS.json"
EXPECTED = {"four": (12, 93, 296), "five": (15, 67, 400),
            "six": (30, 186, 1144)}
EXPECTED_NEEDLE = {4: 0, 5: 7, 6: 4}
COUNT = {"four": 4, "five": 5, "six": 6}


def analyze():
    with open(SOURCE, encoding="utf-8") as handle:
        source = json.load(handle)
    with open(MIRROR, encoding="utf-8") as handle:
        mirror = json.load(handle)
    assert source["exhaustive_all_physical_final_row"]
    assert source["independent_test_job_success"]
    assert mirror["conclusion"] == "success"
    assert mirror["no_h597_solver_imports"]
    result = {}
    cases_all = []
    for variant in ("four", "five", "six"):
        cases = source["results"][variant]["cases"]
        assert len(cases) == EXPECTED[variant][0]
        assert mirror["results"][variant]["verified"] == len(cases)
        rows_total = 0
        wins_total = 0
        chosen = []
        radius_histogram = Counter()
        for item in cases:
            n, w = item["legal_joint_rows"], item["winning_joint_rows"]
            assert 0 < w < n
            assert sum(map(int, item["all_joint_rows_by_distance"].values())) == n
            assert sum(map(int, item["winning_rows_by_distance"].values())) == w
            radius = min(int(distance) for distance, count in
                         item["winning_rows_by_distance"].items() if count)
            assert radius == item["min_distance"] > 0
            radius_histogram[radius] += 1
            needle = dict(players=COUNT[variant], seed=item["seed"],
                          distance=radius, available=n, winning=w,
                          uniform_volume=w/n,
                          surprisal_bits=log2(n/w),
                          rank_silent=bool(item["rank_silent"]))
            rows_total += n
            wins_total += w
            chosen.append(needle)
            cases_all.append(needle)
        assert (len(cases), wins_total, rows_total) == EXPECTED[variant]
        assert sum(radius_histogram.values()) == len(cases)
        for radius, how_many in radius_histogram.items():
            assert mirror["results"][variant]["distributions"][
                "distance_" + str(radius)] == how_many
        result[variant] = dict(
            count=len(cases), total_joint_choices=rows_total,
            choices_permitting_an_open_hand_win=wins_total,
            choice_weighted_volume=wins_total/rows_total,
            equal_case_mean_volume=sum(x["uniform_volume"] for x in chosen)
                                   / len(chosen),
            one_of_sixteen_or_less=sum(x["uniform_volume"] <= 1/16
                                      for x in chosen),
            exact_one_winning_row=sum(x["winning"] == 1 for x in chosen),
            minimum_seat_changes=dict(sorted(radius_histogram.items())),
            five_hardest=sorted(chosen, key=lambda x:
                               (x["uniform_volume"],x["seed"]))[:5])
        assert result[variant]["one_of_sixteen_or_less"] == (
            EXPECTED_NEEDLE[COUNT[variant]])
    assert len(cases_all) == 57
    result["all"] = dict(
        cases=57,
        choices_permitting_open_hand_win=sum(x["winning"] for x in cases_all),
        total_joint_choices=sum(x["available"] for x in cases_all),
        equal_case_mean_volume=sum(x["uniform_volume"] for x in cases_all)/57,
        hard_cases_le_one_in_sixteen=sum(x["uniform_volume"] <= 1/16
                                        for x in cases_all),
        exactly_one_winning_row=sum(x["winning"] == 1 for x in cases_all),
        radius_one_but_one_in_32_or_less=[
            x for x in cases_all
            if x["distance"] == 1 and x["uniform_volume"] <= 1/32],
    )
    assert result["all"]["choices_permitting_open_hand_win"] == 346
    assert result["all"]["total_joint_choices"] == 1840
    assert result["all"]["hard_cases_le_one_in_sixteen"] == 11
    assert result["all"]["exactly_one_winning_row"] == 9
    assert {x["seed"] for x in result["all"]["radius_one_but_one_in_32_or_less"]} == {
        20589350057, 20589350078, 20589360071}
    return result


if __name__ == "__main__":
    print("H600_EXACT_ARCHIVED_GEOMETRY " + json.dumps(
        analyze(), sort_keys=True))
