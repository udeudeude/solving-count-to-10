"""H548 independent physical mirror of H546 original full-game records.

Independently deals the physical thirty-card deck, applies policies with only
private own hand and publicly attributable previous rounds, then scores
simultaneous singleton counting WITHOUT importing game.play, H546.trial,
H546.first_score or H546.exact_p. Does not optimize the policy or consume
new development/holdout seeds.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path
from random import Random

from h546_rank_safe_coherent_six import H546CoherentSix, H546Opening
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H548_CAPTURED_H546_ORIGINAL_FULL_GAMES.json")
STARTS = (20412160000, 20412161000)
N = 300
MODES = ("H196", "H546_weak", "H546")


def original_physical_deal(seed):
    cards = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(cards)
    hands = [cards[s::6] for s in range(6)]
    assert all(len(h) == 5 for h in hands)
    assert Counter(v for h in hands for v in h) == Counter({v: 3 for v in range(1, 11)})
    return hands


def physical_mirror(seed, mode):
    hands = original_physical_deal(seed)
    policy = {"H196": lambda: champion_standard(6),
              "H546_weak": H546Opening,
              "H546": H546CoherentSix}[mode]()
    rng = Random(seed + 10000000)
    history = []
    target = 1
    for round_number in range(5):
        choices = []
        before = target
        # Commit all cards before updating the target. Each seat sees previous
        # PUBLIC actions only, never a teammate's simultaneous card.
        for s in range(6):
            assert len(hands[s]) == 5 - round_number
            selected = policy(tuple(hands[s]), target, tuple(history), s, rng)
            assert isinstance(selected, int)
            assert selected in hands[s]
            choices.append((s, selected))
        for s, card in choices:
            hands[s].remove(card)
        multiplicity = Counter(card for _, card in choices)
        while multiplicity[target] == 1:
            target += 1
            if target == 11:
                break
        history.append((before, tuple(choices), target))
        if target > 10:
            break
    return int(target > 10), tuple(history)


def binary(row, mode):
    raw = bytes.fromhex(row["flags_hex"][mode])
    assert len(raw) == N and set(raw) <= {0, 1}
    assert sum(raw) == row["wins"][mode]
    return raw


def cohort(archive, start, games=N):
    assert archive["experiment"] == "H546"
    assert archive["source_run"] == "https://github.com/udeudeude/solving-count-to-10/actions/runs/48905720506"
    rows = archive["original_cohorts"]
    assert len(rows) == 2
    assert sorted(r["start"] for r in rows) == list(STARTS)
    row = next(r for r in rows if r["start"] == start)
    assert row["games"] == N and row["players"] == 6 and row["full_game"]
    assert row["no_virgin_championship_holdouts_used"]
    assert row["one_card_standard"] and row["original_physical_decks"]
    stored = {mode: binary(row, mode) for mode in MODES}
    observed = {mode: bytearray() for mode in MODES}
    first_stats = Counter()
    for i in range(games):
        seed = start + i
        histories = {}
        for mode in MODES:
            won, history = physical_mirror(seed, mode)
            assert won == stored[mode][i], (seed, mode, "winner-bit mismatch", won, stored[mode][i])
            observed[mode].append(won)
            assert len(history) <= 5
            for before, plays, after in history:
                assert [s for s, _ in plays] == list(range(6))
                assert before <= after <= 11
            counts = Counter(card for _, card in history[0][1])
            for label, predicate in (
                ("through3", history[0][2] >= 4),
                ("through4", history[0][2] >= 5),
                ("first_row_fatal", any(counts[v] == 3 for v in range(history[0][2], 11))),
            ):
                first_stats[mode + "_" + label] += int(predicate)
            histories[mode] = history
        assert histories["H546"][:3] == histories["H546_weak"][:3]
    if games == N:
        for key in first_stats:
            assert first_stats[key] == row["stats"][key], (start, key, first_stats[key], row["stats"][key])
        for mode in MODES:
            assert bytes(observed[mode]) == stored[mode]
    return {"start": start, "games": games,
            "independently_physically_replayed": True,
            "winner_sums": {mode: sum(v) for mode, v in observed.items()},
            "first_row_stats": dict(first_stats)}


def paired_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n,k) for k in range(min(rescues,regressions)+1)) / 2**n)


def verify_archive_bits(archive):
    assert archive["experiment"] == "H546"
    rows = archive["original_cohorts"]
    assert len(rows) == 2
    for row in rows:
        for mode in MODES:
            binary(row,mode)
    totals = {mode: sum(row["wins"][mode] for row in rows) for mode in MODES}
    assert totals == archive["aggregate_without_recomputed_p"]["wins"]
    paired = {}
    for comparator in ("H196","H546_weak"):
        a = [(a, b) for row in rows for a,b in zip(binary(row, "H546"), binary(row, comparator))]
        rescue = sum(a0==1 and b0==0 for a0,b0 in a)
        regress = sum(a0==0 and b0==1 for a0,b0 in a)
        assert (rescue, regress) == (
            archive["aggregate_without_recomputed_p"]["paired"][comparator]["rescues"],
            archive["aggregate_without_recomputed_p"]["paired"][comparator]["regressions"])
        paired[comparator] = {"rescues":rescue, "regressions":regress,
                              "two_sided_exact_p":paired_p(rescue,regress)}
    return {"wins": totals, "paired": paired}


def skeptical_tampering():
    archive = json.loads(ARCHIVE.read_text())
    reference = verify_archive_bits(archive)
    assert reference["wins"] == {"H196":156, "H546_weak":45, "H546":146}
    assert reference["paired"]["H196"]["rescues"] == 103
    assert reference["paired"]["H196"]["regressions"] == 113
    source = copy.deepcopy(archive)
    source["original_cohorts"][0]["flags_hex"]["H196"] = "ff" + source["original_cohorts"][0]["flags_hex"]["H196"][2:]
    try:
        verify_archive_bits(source)
    except AssertionError:
        pass
    else:
        raise AssertionError("nonbinary corrupt winner flag went undetected")
    source = copy.deepcopy(archive)
    source["original_cohorts"][0]["flags_hex"]["H196"] = (
        ("01" if source["original_cohorts"][0]["flags_hex"]["H196"][:2] == "00" else "00") +
        source["original_cohorts"][0]["flags_hex"]["H196"][2:])
    try:
        cohort(source,STARTS[0],1)
    except AssertionError:
        pass
    else:
        raise AssertionError("single corrupted outcome was not detected by physical mirror")
    source = copy.deepcopy(archive)
    source["original_cohorts"][0]["start"] += 1
    try:
        verify_archive_bits(source)
        cohort(source,STARTS[0],1)
    except (AssertionError, StopIteration):
        pass
    else:
        raise AssertionError("altered seed provenance accepted")
    return {"archive_skeptics_passed":True,"totals":reference}


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--start",type=int,choices=STARTS)
    parser.add_argument("--skeptic",action="store_true")
    args=parser.parse_args()
    a=json.loads(ARCHIVE.read_text())
    if args.skeptic:
        print("H548_SKEPTIC",json.dumps(skeptical_tampering(),sort_keys=True))
    else:
        assert args.start in STARTS
        print("H548_COMPLETE",json.dumps({"source":verify_archive_bits(a),
              "physical_mirror":cohort(a,args.start)},sort_keys=True),flush=True)
