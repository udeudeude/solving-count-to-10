"""H517 second-source H514 independent full original opening physical audit.

NO import of h514_opening_contention; this reconstructs every source outcome
independently from actual deck and private legal choices. H514 source archive
is read as untrusted immutable evidence to falsify with physical replay.
"""
import argparse
import json
from collections import Counter
from math import comb
from pathlib import Path
from random import Random

from game import deal
from standard_champions import champion_standard
from h513_private_contention_thinning import closed_form_best

ARCHIVE = Path(__file__).with_name("H516_CAPTURED_H514_ORIGINAL_OPENINGS.json")
BLOCKS = {
    4: (20409840000, 20409841000),
    5: (20409850000, 20409851000),
    6: (20409860000, 20409861000),
}
MODES = ("champion", "optimal_private", "uniform_third",
         "naive_own", "always_offer")
COIN_OFFSET = {"optimal_private": 514013, "uniform_third": 514017,
               "naive_own": 514019, "always_offer": 514023}


def load_archive():
    archive = json.loads(ARCHIVE.read_text())
    assert archive["run_id"] == 48813871614
    cohorts = archive["cohorts"]
    assert len(cohorts) == 6
    assert {(c["players"], c["start"]) for c in cohorts} == {
        (n, start) for n in BLOCKS for start in BLOCKS[n]}
    return archive


def independent_moves(hands, n, seed, mode):
    rows = []
    rng = Random(seed + 10000000 if mode == "champion"
                 else seed + 10000000 + COIN_OFFSET[mode])
    policy = champion_standard(n) if mode == "champion" else None
    q = closed_form_best(n)["optimal_q_one_copy"]
    for seat, hand in enumerate(hands):
        if mode == "champion":
            card = policy(tuple(hand), 1, (), seat, rng)
        else:
            num = sum(v == 1 for v in hand)
            if mode == "optimal_private":
                p = q if num == 1 else 1
            elif mode == "uniform_third":
                p = 1/3
            elif mode == "naive_own":
                p = (0, 1/3, 1/2, 1)[num]
            elif mode == "always_offer":
                p = 1
            else:
                raise ValueError("unknown mode")
            # Short-circuit random draw for zero private copies, as an
            # actual independent player must.
            send = num > 0 and rng.random() < p
            card = 1 if send else min(v for v in hand if v != 1)
        assert isinstance(card, int) and card in hand, (n, seed, seat, card)
        rows.append((seat, card))
    assert len(rows) == n
    return tuple(rows)


def independent_count(hands, rows):
    assert tuple(s for s, c in rows) == tuple(range(len(hands)))
    counts = Counter(value for seat, value in rows)
    target = 1
    for rank in range(1, 11):
        if target == rank and counts[rank] == 1:
            target += 1
        else:
            break
    return {
        "rank1_singleton": int(counts[1] == 1),
        "target_after": target,
        "rank1_dead": int(counts[1] == 3),
        "rank1_copies_played": counts[1],
    }


def verify_archive_counts(cohort):
    assert cohort["games"] == 500
    assert cohort["players"] in BLOCKS
    assert cohort["start"] in BLOCKS[cohort["players"]]
    assert tuple(sorted(cohort["flags_hex"])) == tuple(sorted(MODES))
    for m in MODES:
        flags = bytes.fromhex(cohort["flags_hex"][m])
        assert len(flags) == 500 and set(flags).issubset({0, 1})
        assert sum(flags) == cohort["counted_first_rank"][m]
        assert sum(cohort["target_after_one_row"][m].values()) == 500
        assert cohort["rank1_copies_revealed"][m]["rank1_counted"] == sum(flags)
    reference = bytes.fromhex(cohort["flags_hex"]["champion"])
    for m in MODES[1:]:
        actual = bytes.fromhex(cohort["flags_hex"][m])
        rescue = sum(a == 1 and b == 0 for a, b in zip(actual, reference))
        regression = sum(a == 0 and b == 1
                         for a, b in zip(actual, reference))
        source = cohort["against_champion_first_rank"][m]
        assert rescue == source["better"]
        assert regression == source["worse"]
        assert rescue - regression == source["net"]


def verify_one(cohort, games=500):
    verify_archive_counts(cohort)
    assert 1 <= games <= 500
    n, start = cohort["players"], cohort["start"]
    observed_counts = Counter()
    observed_targets = {m: Counter() for m in MODES}
    observed_spent = {m: Counter() for m in MODES}
    original_owner_types = Counter()
    class_counted = {m: Counter() for m in MODES}
    for i in range(games):
        seed = start + i
        hands = deal(n, Random(seed))
        assert tuple(map(len, hands)) == ((8, 8, 7, 7) if n == 4 else
                                         (30//n,) * n)
        assert Counter(v for h in hands for v in h) == Counter({
            v: 3 for v in range(1, 11)})
        occupancy = sorted(sum(v == 1 for v in h) for h in hands)
        o = tuple(v for v in occupancy if v)
        classification = {(1, 1, 1): "triple",
                          (1, 2): "pair", (3,): "monopoly"}[o]
        original_owner_types[classification] += 1
        for mode in MODES:
            moves = independent_moves(hands, n, seed, mode)
            score = independent_count(hands, moves)
            bit = bytes.fromhex(cohort["flags_hex"][mode])[i]
            assert score["rank1_singleton"] == bit, (
                n, seed, mode, score, bit)
            observed_counts[mode] += bit
            observed_targets[mode][str(score["target_after"])] += 1
            observed_spent[mode]["rank1_copies_" + str(
                score["rank1_copies_played"])] += 1
            if score["rank1_dead"]:
                observed_spent[mode]["rank1_irreversibly_dead"] += 1
            if bit:
                observed_spent[mode]["rank1_counted"] += 1
            class_counted[mode][classification + "_counted"] += bit
    if games == 500:
        for m in MODES:
            assert observed_counts[m] == cohort["counted_first_rank"][m]
            for k, v in cohort["target_after_one_row"][m].items():
                assert observed_targets[m][k] == v
            for k, v in cohort["rank1_copies_revealed"][m].items():
                assert observed_spent[m][k] == v
            for k, v in cohort["rank1_success_by_class"][m].items():
                assert class_counted[m][k] == v
        assert dict(original_owner_types) == cohort["rank1_multiplicity_class"]
    return {"players": n, "start": start, "replayed": games,
            "winner_flags_all_modes_match": True,
            "reconstructed": dict(observed_counts)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    p.add_argument("--start", type=int, required=True)
    args = p.parse_args()
    a = load_archive()
    c = next(x for x in a["cohorts"]
             if x["players"] == args.players and x["start"] == args.start)
    result = verify_one(c, 500)
    print("H517_INDEPENDENT_PHYSICAL_PASS " + json.dumps(
        result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
