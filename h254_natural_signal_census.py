"""H254: independent natural, policy-blind opportunity audit for H253.

Only H220/H216/H196 actually play full original games. H251/H253 decisions
are scored as one-round counterfactuals, never represented as actual wins.
"""
import argparse
import json
from collections import Counter
from math import log2
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h251_zero_cost_noisy import noisy_action
from h253_self_preserving_pulse import safe_positive_action
from standard_champions import champion_standard

COHORTS = {
    4: (1763600000, 1764600000),
    5: (1765600000, 1766600000),
    6: (1767600000, 1768600000),
}
GAMES = 250


def empirical_information(stats, label):
    """Pooled binary marginal information in bits, NOT a usable public posterior."""
    a = [stats[label + "_marker_true"], stats[label + "_marker_false"],
         stats[label + "_silent_true"], stats[label + "_silent_false"]]
    total = sum(a)
    if not total:
        return 0.0
    mark = (a[0] + a[1], a[2] + a[3])
    owns = (a[0] + a[2], a[1] + a[3])
    info = 0.0
    for idx, n in enumerate(a):
        if n:
            mi, oi = (0, 0) if idx == 0 else (
                (0, 1) if idx == 1 else ((1, 0) if idx == 2 else (1, 1)))
            info += n / total * log2(n * total / (mark[mi] * owns[oi]))
    return info


def audit_round(hands, history, winner):
    """Only the independent auditor sees full physical deal and outcome."""
    counts = Counter()
    if len(history) < 2 or history[1][0] < 3:
        return counts
    first, second = history[:2]
    own = [list(h) for h in hands]
    for seat, value in first[1]:
        own[seat].remove(value)
    target, baseline_moves, after = second
    variants = {"H251": [], "H253": []}
    new_true = 0
    for seat, baseline in baseline_moves:
        private = tuple(own[seat])
        if baseline not in private:
            raise AssertionError("champion chose card absent from own hand")
        truth = target in private
        old = noisy_action(private, target, baseline)
        new = safe_positive_action(private, target, baseline)
        if old not in private or new not in private:
            raise AssertionError("candidate chose card absent from own hand")
        if (baseline >= target) != (old >= target) or (old >= target) != (new >= target):
            raise AssertionError("useful-card selection altered")
        if new != old:
            if not (truth and new == 1 and old < target and baseline < target):
                raise AssertionError("new marker not freely truthful")
            new_true += 1
            counts["new_true_plays"] += 1
        for label, played in (("H251", old), ("H253", new)):
            variants[label].append((seat, played))
            status = ("marker" if played == 1 else "silent")
            status += "_true" if truth else "_false"
            counts[label + "_" + status] += 1
            if played != baseline:
                counts[label + "_modified_plays"] += 1
        counts["seats"] += 1
        counts["holders"] += int(truth)
    counts["eligible_games"] += 1
    counts["qualified_defeats"] += int(not winner)
    counts["games_with_new_true"] += int(new_true > 0)
    counts["defeats_with_new_true"] += int(new_true > 0 and not winner)
    counts["new_true_plays_in_defeats"] += new_true if not winner else 0
    for label, moves in variants.items():
        prefix = (first, (target, tuple(moves), after))
        if independent_replay(hands, prefix) != after:
            raise AssertionError("independent physical 2-round count drift")
    if counts["H251_marker_false"] != counts["H253_marker_false"]:
        raise AssertionError("extra false information added")
    if counts["H253_marker_true"] - counts["H251_marker_true"] != new_true:
        raise AssertionError("new pulse accounting mismatch")
    return counts


def cohort(players, start, games):
    if players not in COHORTS or start not in COHORTS[players] or not 2 <= games <= GAMES:
        raise ValueError("H254 frozen count/start/game range only")
    policy = champion_standard(players)
    totals = Counter()
    witnesses = {}
    for i in range(games):
        seed = start + i
        hands = deal(players, Random(seed))
        expected = (8, 8, 7, 7) if players == 4 else (30 // players,) * players
        if tuple(map(len, hands)) != expected:
            raise AssertionError("wrong original 30-card hand lengths")
        won, history = play(hands, policy, Random(seed + 10_000_000),
                            trace=True, cards_per_turn=1)
        if bool(independent_replay(hands, history) > 10) != bool(won):
            raise AssertionError("original independent count disagrees")
        for round_i, (_, moves, _) in enumerate(history):
            active = tuple(p for p, h in enumerate(hands) if round_i < len(h))
            if tuple(p for p, _ in moves) != active:
                raise AssertionError("one card per active seat / no attribution")
        totals["games"] += 1
        totals["champion_wins"] += int(won)
        outcome = audit_round(hands, history, won)
        totals.update(outcome)
        if outcome["new_true_plays"]:
            witnesses.setdefault("new_true", seed)
            if not won:
                witnesses.setdefault("new_true_in_defeat", seed)
        if outcome["H253_marker_false"]:
            witnesses.setdefault("false_rank1", seed)
        if (i + 1) % 50 == 0:
            print("H254_PROGRESS", players, start, i + 1, flush=True)
    result = {
        "players": players, "start": start, "games": games,
        "counts": dict(sorted(totals.items())),
        "pooled_mutual_information_bits": {
            k: round(empirical_information(totals, k), 9)
            for k in ("H251", "H253")},
        "witnesses": witnesses,
    }
    print("H254_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int)
    parser.add_argument("start", type=int)
    parser.add_argument("games", type=int)
    args = parser.parse_args()
    cohort(args.players, args.start, args.games)
