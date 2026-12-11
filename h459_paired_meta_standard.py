"""H459 independent byte-level paired meta-analysis of H450 and H455.

Retrospective disjoint development samples, not new wins or confirmatory
post-selection evidence. Uses no player secret information or card-policy code.
"""
from copy import deepcopy
import json
from math import comb
from pathlib import Path

SOURCES = {
    "H450": "H453_CAPTURED_H450_ORIGINAL_RECORDS.json",
    "H455": "H456_CAPTURED_H455_ORIGINAL_RECORDS.json",
}
MODES = ("nominee", "broadcast")


def exact_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    tail = sum(comb(n, k) for k in range(min(rescues, regressions) + 1))
    return min(1.0, 2 * tail / (2 ** n))


def read_sources():
    return {trial: json.loads(Path(path).read_text())
            for trial, path in SOURCES.items()}


def vector(text, n):
    data = bytes.fromhex(text)
    assert len(data) == n and set(data) <= {0, 1}
    return tuple(data)


def analyze(documents):
    assert set(documents) == set(SOURCES)
    all_seeds = set()
    result = {}
    for players in (4, 5, 6):
        report = {}
        for label in MODES:
            controls = wins = rescues = regressions = changes = 0
            blocks = []
            for trial in ("H450", "H455"):
                source = documents[trial]
                assert source["experiment"] == trial
                selected = sorted((b for b in source["blocks"]
                                   if b["players"] == players),
                                  key=lambda b: b["start"])
                assert len(selected) == 2
                for b in selected:
                    n, start = b["games"], b["start"]
                    assert n == 300
                    if label == "nominee":
                        sample = set(range(start, start + n))
                        assert not all_seeds.intersection(sample)
                        all_seeds.update(sample)
                    name = label if trial == "H450" else "strict_" + label
                    flag = b["flags_hex"]
                    champion = vector(flag["champion"], n)
                    challenger = vector(flag[name], n)
                    changed = vector(flag[name + "_changed"], n)
                    if trial == "H455":
                        old = vector(flag["old_" + label], n)
                        old_changed = vector(flag["old_" + label + "_changed"], n)
                        assert challenger == old and changed == old_changed
                    assert sum(champion) == b["wins"]["champion"]
                    assert sum(challenger) == b["wins"][name]
                    assert all(changed[i] or champion[i] == challenger[i]
                               for i in range(n))
                    rs = sum(x and not y for x, y in zip(challenger, champion))
                    rg = sum(y and not x for x, y in zip(challenger, champion))
                    stat = b["paired"][name]
                    assert rs == stat["rescues"] and rg == stat["regressions"]
                    assert sum(changed) >= rs + rg
                    counters = b["diagnostic"] if trial == "H450" else b["mechanisms"]
                    assert sum(changed) == counters[name + "_changed"]
                    assert abs(exact_p(rs, rg) - stat["exact_two_sided_p"]) < 1e-12
                    controls += sum(champion)
                    wins += sum(challenger)
                    rescues += rs
                    regressions += rg
                    changes += sum(changed)
                    blocks.append({
                        "trial": trial, "start": start,
                        "champion_wins": sum(champion),
                        "challenger_wins": sum(challenger),
                        "rescues": rs, "regressions": rg,
                        "changed_games": sum(changed),
                    })
            assert controls - wins == regressions - rescues
            report[label] = {
                "original_deals": 1200, "champion_wins": controls,
                "challenger_wins": wins,
                "rescues": rescues, "regressions": regressions,
                "net": rescues - regressions, "changed_games": changes,
                "exact_p_two_sided_exploratory": exact_p(rescues, regressions),
                "blocks": blocks,
            }
        assert report["nominee"]["champion_wins"] == report["broadcast"]["champion_wins"]
        result[str(players)] = report
    assert len(all_seeds) == 3600
    return {
        "experiment": "H459",
        "source_deals": 3600,
        "source": SOURCES,
        "analysis_scope": "retrospective four-block per count paired meta-analysis; NOT new/independent championship confirmation",
        "results": result,
    }


if __name__ == "__main__":
    print("H459_COMPLETE " + json.dumps(analyze(read_sources()), sort_keys=True))
