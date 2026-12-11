"""H458: independent mechanistic replay of all changed H450/H455 ORIGINAL games.

This is POSTGAME forensics, not a live strategy. Hidden opponent cards are read
ONLY AFTER picking seeds from immutable source change flags. Replay from the
same full 30-card original shuffle; no chromosome/secret-hand policy input.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h450_public_filler_bank import H450Scarcity, paired
from h455_strict_filler_repair import H455Strict, STAGE, ROUNDS
from standard_champions import champion_standard

FILES = {"H450": "H453_CAPTURED_H450_ORIGINAL_RECORDS.json",
         "H455": "H456_CAPTURED_H455_ORIGINAL_RECORDS.json"}
MODES = {"H450": ("nominee", "broadcast"),
         "H455": ("strict_nominee", "strict_broadcast")}


def bits(hex_text, size):
    raw = bytes.fromhex(hex_text)
    assert len(raw) == size and set(raw) <= {0, 1}
    return raw


def classify(oldrow, newrow, target):
    """Pure public two-row comparison, no access to anyone's secret hands."""
    before = sum(v == target for v in oldrow.values())
    after = sum(v == target for v in newrow.values())
    switched = tuple(s for s in oldrow if oldrow[s] != newrow[s])
    assert after == before + len(switched)
    assert all(oldrow[s] < target and newrow[s] == target for s in switched)
    return {
        "before": before,
        "after": after,
        "seats": switched,
        "type": ("destroyed_singleton" if before == 1 else
                 "created_singleton" if before == 0 and after == 1 else
                 "other"),
    }


def analyze(trial, players):
    if trial not in FILES or players not in (4, 5, 6):
        raise ValueError("H458 restricted to two archived 4/5/6 original trials")
    archive = json.loads(Path(FILES[trial]).read_text())
    assert archive["experiment"] == trial
    blocks = sorted((b for b in archive["blocks"]
                     if b["players"] == players), key=lambda b: b["start"])
    assert len(blocks) == 2
    totals = Counter()
    examples = {}
    checked = []
    for b in blocks:
        start, games = b["start"], b["games"]
        assert games == 300 and b["players"] == players
        reference = bits(b["flags_hex"]["champion"], games)
        for mode in MODES[trial]:
            actual = bits(b["flags_hex"][mode], games)
            changed = bits(b["flags_hex"][mode + "_changed"], games)
            pair = paired(actual, reference)
            assert pair["rescues"] == b["paired"][mode]["rescues"]
            assert pair["regressions"] == b["paired"][mode]["regressions"]
            assert sum(actual) == b["wins"][mode]
            assert sum(changed) == sum(1 for i in range(games) if changed[i])
            totals[(mode, "total_games")] += games
            totals[(mode, "changes")] += sum(changed)
            totals[(mode, "wins_champion")] += sum(reference)
            totals[(mode, "wins_challenger")] += sum(actual)
            for i in range(games):
                if not changed[i]:
                    assert actual[i] == reference[i], (start, i, mode)
                    continue
                seed = start + i
                original = deal(players, Random(seed))
                assert tuple(map(len, original)) == (
                    (8, 8, 7, 7) if players == 4 else (30 // players,) * players)
                assert Counter(v for hand in original for v in hand) == Counter(
                    {v: 3 for v in range(1, 11)})
                policy = (H450Scarcity(players, mode) if trial == "H450" else
                          H455Strict(players, mode.replace("strict_", "")))
                win0, hist0 = play(original, champion_standard(players),
                                   Random(seed + 10000000), trace=True)
                win1, hist1 = play(original, policy,
                                   Random(seed + 10000000), trace=True)
                assert int(win0) == reference[i] and int(win1) == actual[i]
                assert (independent_replay(original, hist0) > 10) == win0
                assert (independent_replay(original, hist1) > 10) == win1
                assert hist0[:STAGE[players]] == hist1[:STAGE[players]]
                assert len(hist0) > STAGE[players] and len(hist1) > STAGE[players]
                assert hist0 != hist1
                t = hist0[STAGE[players]][0]
                assert hist1[STAGE[players]][0] == t
                oldrow = dict(hist0[STAGE[players]][1])
                newrow = dict(hist1[STAGE[players]][1])
                c = classify(oldrow, newrow, t)
                shown = Counter(v for _t, moves, _u in hist0[:STAGE[players]]
                                for _s, v in moves)
                remain = [list(hand) for hand in original]
                for _t, moves, _u in hist0[:STAGE[players]]:
                    for seat, rank in moves:
                        remain[seat].remove(rank)
                assert sum(h.count(t) for h in remain) == 3 - shown[t]
                outcome = ("regress" if win0 and not win1 else
                           "rescue" if win1 and not win0 else "neutral")
                totals[(mode, "changed_" + outcome)] += 1
                totals[(mode, outcome, c["type"])] += 1
                totals[(mode, "changed_seats")] += len(c["seats"])
                totals[(mode, "changed_multi_seat")] += (len(c["seats"]) > 1)
                totals[(mode, "changed_single_seat")] += (len(c["seats"]) == 1)
                totals[(mode, "before_target_" + str(c["before"]))] += 1
                totals[(mode, "target_" + str(t), outcome)] += 1
                if outcome == "regress" and players == 4:
                    # Exact logical theorem: a winning final round necessarily
                    # has one target, and injecting another always kills it.
                    assert c["before"] == 1 and c["after"] >= 2
                    assert c["type"] == "destroyed_singleton"
                for seat in c["seats"]:
                    # Purely private/public upper bound on opponent target copies
                    # available before the row. NOT a prediction of their action.
                    opp = 3 - shown[t] - remain[seat].count(t)
                    assert opp >= 0
                    totals[(mode, "seat_opponent_target_upper_" + str(opp))] += 1
                    if opp == 0:
                        # If no opponent can hold a target, a new collision is
                        # impossible: independently checked from full hands.
                        assert all(t not in remain[s] for s in range(players)
                                   if s != seat)
                        totals[(mode, "certified_zero_other_copies")] += 1
                label = f"{mode}_{outcome}_{c['type']}"
                examples.setdefault(label, seed)
                checked.append((seed, mode, outcome, c["type"],
                                c["before"], c["after"], len(c["seats"])))
    # Structural consistency checks across complete original outcome vectors.
    for mode in MODES[trial]:
        assert totals[(mode, "changes")] == sum(
            totals[(mode, "changed_" + outcome)] for outcome in
            ("regress", "rescue", "neutral"))
        assert totals[(mode, "wins_challenger")] - totals[(mode, "wins_champion")] == (
            totals[(mode, "changed_rescue")] -
            totals[(mode, "changed_regress")])
        assert totals[(mode, "total_games")] == 600
    stats = {mode: {str(k[1:]): int(v) for k, v in totals.items()
                    if k[0] == mode} for mode in MODES[trial]}
    output = {
        "experiment": "H458",
        "trial": trial, "players": players,
        "archived_original_games": 600,
        "physically_replayed_only_changed_games": len(checked),
        "forensic_not_live_policy": True,
        "counts": stats,
        "first_example": examples,
        "selected_cases": checked,
        "observational": "H458 reuses old development cohorts, no new prospective wins",
    }
    print("H458_COMPLETE " + json.dumps(output, sort_keys=True), flush=True)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--trial", required=True, choices=sorted(FILES))
    parser.add_argument("--players", type=int, required=True, choices=(4, 5, 6))
    args = parser.parse_args()
    analyze(args.trial, args.players)
