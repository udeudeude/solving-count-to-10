"""H612: independently physically replay H611 FIVE discordant outcomes.

Retrospective, on H611's ALREADY OBSERVED test block: this is a mechanism
audit, neither a new development cohort nor new qualification evidence.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h611_weighted_holder_atlas import STARTS, CAP, observe, masks_from_train, \
    LearnedTurnstile, classify, paired


def residual(original, trace):
    hands = [Counter(x) for x in original]
    for _before, moves, _after in trace:
        for seat, rank in moves:
            assert hands[seat][rank] >= 1
            hands[seat][rank] -= 1
    return Counter({rank: sum(h[rank] for h in hands) for rank in range(1, 11)})


def audit(games=200):
    if not 2 <= games <= 200:
        raise ValueError("pre-registered FIVE development only")
    n = 5
    start, test_start = STARTS[n]
    train, train_status, _ = observe(n, start, games)
    _global, by_source = masks_from_train(n, train)
    group = Counter()
    details = []
    winflags = {"champion": [], "learned": []}
    for k in range(games):
        seed = test_start + k
        original = deal(n, Random(seed))
        runs = {}
        for name, policy in (("champion", champion_standard(n)),
                             ("learned", LearnedTurnstile(n, by_source))):
            runs[name] = play(original, policy, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            won, trace = runs[name]
            assert (independent_replay(original, trace) > 10) == won
            assert len(trace) <= CAP[n]
            winflags[name].append(int(won))
        champ, learned = runs["champion"], runs["learned"]
        state, event = classify(n, original, champ[1], seed)
        group["states_" + state] += 1
        if champ[1] == learned[1]:
            continue
        assert state in ("split", "private_double"), (seed, state)
        assert champ[1][:4] == learned[1][:4]
        index = CAP[n] - 2
        row_a = champ[1][index]
        row_b = learned[1][index]
        changes = [(seat, a[1], b[1]) for seat, (a, b) in
                   enumerate(zip(row_a[1], row_b[1])) if a != b]
        assert all(seat == a[0] == b[0] for seat, a, b in
                   ((i, row_a[1][i], row_b[1][i]) for i in range(n)))
        assert changes
        target = row_a[0]
        effect = ("rescue" if learned[0] and not champ[0] else
                  "regression" if champ[0] and not learned[0] else
                  "no_win_change")
        group[effect] += 1
        group[state + "_" + effect] += 1
        group["any_changed"] += 1
        group["changed_seats"] += len(changes)
        for seat, old, new in changes:
            if new == target and old != target:
                group["forced_target"] += 1
            elif old == target and new != target:
                group["suppressed_target"] += 1
            else:
                raise AssertionError("not a legal target-access change")
            if old > target or new > target:
                group["future_rank_involved"] += 1
            if old < target or new < target:
                group["obsolete_rank_involved"] += 1
        pre = champ[1][:index]
        before = residual(original, pre)
        after_a = residual(original, champ[1][:index+1])
        after_b = residual(original, learned[1][:index+1])
        newly_dead_b = [rank for rank in range(row_b[2], 11)
                        if before[rank] > 0 and after_b[rank] == 0]
        newly_dead_a = [rank for rank in range(row_a[2], 11)
                        if before[rank] > 0 and after_a[rank] == 0]
        group["learned_newly_dead_needed"] += bool(newly_dead_b)
        group["champ_newly_dead_needed"] += bool(newly_dead_a)
        group["learned_target_advanced_more"] += (row_b[2] > row_a[2])
        group["learned_target_advanced_less"] += (row_b[2] < row_a[2])
        details.append({
            "seed": seed, "pre_target": target,
            "offline_true_holder_type": state,
            "outcome": effect, "champion_win": bool(champ[0]),
            "learned_win": bool(learned[0]), "changed_seats": changes,
            "champion_penultimate": list(row_a[1]),
            "learned_penultimate": list(row_b[1]),
            "champion_after_target": row_a[2], "learned_after_target": row_b[2],
            "new_dead_needed_champion": newly_dead_a,
            "new_dead_needed_learned": newly_dead_b,
        })
    comparison = paired(winflags["learned"], winflags["champion"])
    assert len(details) == group["any_changed"]
    assert sum(1 for e in details if e["outcome"] == "rescue") == comparison["rescues"]
    assert sum(1 for e in details if e["outcome"] == "regression") == comparison["regressions"]
    report = dict(experiment="H612 retrospective H611 FIVE source forensics",
                  source_study="H611", players=5, games=games,
                  starts=STARTS[n], train_status=train_status,
                  masks=list(by_source), summary=dict(group),
                  comparison=comparison, individual_changed_games=details,
                  all_games_original_physical_independent_replay=True,
                  caveat="same frozen H611 test deals; offline hidden ownership ONLY for diagnosis; no new strategy or trial")
    print("H612_COMPLETE " + json.dumps(report, sort_keys=True), flush=True)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--games", type=int, default=200)
    args = parser.parse_args()
    audit(args.games)
