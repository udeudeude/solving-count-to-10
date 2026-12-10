"""H365: independent exact original-deck audit of H364 FIVE paired-coordinate barriers.

This code does not use H364's posterior world enumerator, score function,
pair search, or live private hands. It only imports the two finalized public
codebooks for comparison, then independently enumerates all hypothetical
original physical 30-card deals consistent with the first four public rounds.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import factorial, prod
from random import Random
import json

from game import deal, play
from exact_belief import candidate_pairs, prior_play_compatible
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio, h216_five_plan
from h364_five_two_flip_portfolio import H364FivePairFlip, h364_five_plan

WITNESSES = (19161000222, 19161000233, 19162000073)
SCALE = factorial(6) ** 5 // 6 ** 10
assert SCALE * 6 ** 10 == factorial(6) ** 5


def advance(target, choices):
    counts = Counter(choices)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def terminal_win(target, pairs, actions):
    """Two independently replayed simultaneous rounds with card conservation."""
    first = []
    last = []
    for pair, action in zip(pairs, actions):
        remaining = list(pair)
        remaining.remove(action)
        assert len(remaining) == 1
        first.append(action)
        last.append(remaining[0])
    return int(advance(advance(target, first), last) > 10)


def abstract_physical_counterexample():
    """Constructive TWO-seat strict coordination barrier on a physical 30-deck."""
    terminal = ((6, 7), (5, 10), (5, 8), (4, 7), (3, 9))
    earlier = (
        (9, 3, 10, 4, 1),
        (2, 3, 8, 1, 10),
        (2, 6, 7, 4, 8),
        (2, 6, 9, 1, 5),
    )
    original = [tuple(earlier[r][s] for r in range(4)) + terminal[s]
                for s in range(5)]
    assert all(len(h) == 6 for h in original)
    assert Counter(v for hand in original for v in hand) == Counter(
        {v: 3 for v in range(1, 11)})
    current = 1
    row_targets = []
    for row in earlier:
        current = advance(current, row)
        row_targets.append(current)
    assert row_targets == [2, 4, 5, 7]
    first = (7, 5, 5, 7, 9)
    assert not terminal_win(7, terminal, first)
    for seat in range(5):
        switched = list(first)
        switched[seat] = next(v for v in terminal[seat] if v != first[seat])
        assert not terminal_win(7, terminal, switched)
    both = (6, 5, 8, 7, 9)
    assert terminal_win(7, terminal, both)
    return dict(prefix_targets=row_targets, terminal_pairs=terminal,
                losing_row=first, winning_two_seat_row=both,
                jointly_flipped_seats=[0, 2])


def posterior_worlds(public):
    """Second implementation using per-seat six-card multiset permutations."""
    shown = Counter(value for _t, moves, _a in public for _s, value in moves)
    remaining = Counter({v: 3 - shown[v] for v in range(1, 11)})
    assert all(n >= 0 for n in remaining.values())
    assert sum(remaining.values()) == 10
    prior = [Counter(value for _t, moves, _a in public for seat, value in moves
                     if seat == s) for s in range(5)]
    charter = CountCertificateCharter(5, "count_rotate_certificate")
    all_pairs = candidate_pairs(list(remaining.elements()))
    options = [tuple(p for p in all_pairs
                     if prior_play_compatible(charter, p, public, s))
               for s in range(5)]
    assert all(options)
    ways = {}
    for s in range(5):
        for pair in options[s]:
            multiplicities = prior[s] + Counter(pair)
            assert sum(multiplicities.values()) == 6
            divisor = prod(factorial(x) for x in multiplicities.values())
            assert factorial(6) % divisor == 0
            ways[(s, pair)] = factorial(6) // divisor
    worlds = []

    def dfs(seat, unassigned, picked, weight):
        if seat == 5:
            assert not +unassigned
            worlds.append((tuple(picked), weight))
            return
        for pair in options[seat]:
            need = Counter(pair)
            if any(unassigned[v] < n for v, n in need.items()):
                continue
            next_left = unassigned.copy()
            next_left.subtract(need)
            picked.append(pair)
            dfs(seat + 1, next_left, picked,
                weight * ways[(seat, pair)])
            picked.pop()

    dfs(0, remaining, [], 1)
    return worlds, options, tuple(remaining[v] for v in range(1, 11))


def audit_witness(seed):
    physical = deal(5, Random(seed))
    wo, ho = play(physical, H216FivePortfolio(), Random(seed + 10000000),
                  trace=True, cards_per_turn=1)
    wn, hn = play(physical, H364FivePairFlip(), Random(seed + 10000000),
                  trace=True, cards_per_turn=1)
    assert ho[:4] == hn[:4] and len(ho) > 4 and len(hn) > 4
    assert (independent_replay(physical, ho) > 10) == wo
    assert (independent_replay(physical, hn) > 10) == wn
    public = ho[:4]
    target = public[-1][2]
    old, old_mass, old_meta = h216_five_plan(public)
    new, new_mass, new_meta = h364_five_plan(public)
    assert old and new and old_mass == new_mass
    worlds, options, _remaining = posterior_worlds(public)
    assert len(worlds) == old_meta[0] == new_meta[0]
    mass = sum(wt for _pairs, wt in worlds)
    assert mass == SCALE * old_mass

    def table_score(tables):
        return sum(wt * terminal_win(target, pairs,
                       [tables[s][pairs[s]] for s in range(5)])
                   for pairs, wt in worlds)

    old_score, new_score = table_score(old), table_score(new)
    assert old_score == SCALE * old_meta[2]
    assert new_score == SCALE * new_meta[2]
    assert new_score > old_score

    # Independently calculate ALL single-type gains and ALL cross-seat
    # interactions in one pass over the original-deck posterior.
    gains = defaultdict(int)
    interactions = defaultdict(int)
    for pairs, wt in worlds:
        base = [old[s][pairs[s]] for s in range(5)]
        base_win = terminal_win(target, pairs, base)
        singles = {}
        for s in range(5):
            if pairs[s][0] == pairs[s][1]:
                continue
            trial = list(base)
            trial[s] = next(v for v in pairs[s] if v != base[s])
            score = terminal_win(target, pairs, trial)
            singles[s] = score
            gains[(s, pairs[s])] += wt * (score - base_win)
        for s, t in combinations(singles, 2):
            trial = list(base)
            trial[s] = next(v for v in pairs[s] if v != base[s])
            trial[t] = next(v for v in pairs[t] if v != base[t])
            both_win = terminal_win(target, pairs, trial)
            interactions[((s, pairs[s]), (t, pairs[t]))] += wt * (
                both_win - singles[s] - singles[t] + base_win)
    keys = [(s, p) for s in range(5) for p in options[s] if p[0] != p[1]]
    best_pair, best_gain, barrier_count, positive_pairs = None, 0, 0, 0
    for ka, kb in combinations(keys, 2):
        if ka[0] == kb[0]:
            continue
        pair_gain = gains[ka] + gains[kb] + interactions.get((ka, kb), 0)
        if pair_gain > 0:
            positive_pairs += 1
            if gains[ka] <= 0 and gains[kb] <= 0:
                barrier_count += 1
            if pair_gain > best_gain:
                best_pair, best_gain = (ka, kb), pair_gain
    changed = [(s, pair, old[s][pair], new[s][pair])
               for s in range(5) for pair in options[s]
               if old[s][pair] != new[s][pair]]
    assert len(changed) >= 2
    return {
        "seed": seed, "public_target": target, "compatible_worlds": len(worlds),
        "physical_ordered_hand_mass": mass, "original_weight_scale": SCALE,
        "baseline_score": old_score, "coupled_score": new_score,
        "improvement_probability": round((new_score-old_score)/mass, 10),
        "changed_private_types": changed, "maximum_single_gain": max(gains.values()),
        "strictly_beneficial_joint_pairs": positive_pairs,
        "strict_two_negative_single_barriers": barrier_count,
        "best_pair_types": best_pair, "best_pair_gain": best_gain,
        "actual_h216_victory": bool(wo), "actual_h364_victory": bool(wn),
    }


def main():
    print("H365_ABSTRACT_CERTIFICATE " + json.dumps(
        abstract_physical_counterexample(), sort_keys=True), flush=True)
    reports = []
    for seed in WITNESSES:
        report = audit_witness(seed)
        print("H365_INDEPENDENT_WITNESS " + json.dumps(
            report, sort_keys=True), flush=True)
        reports.append(report)
    print("H365_COMPLETE " + json.dumps({
        "audited_original_deal_witnesses": len(reports),
        "strict_posterior_improvements": sum(
            d["coupled_score"] > d["baseline_score"] for d in reports),
        "physical_replays": 2 * len(reports),
        "states_with_verified_two_negative_single_barrier": sum(
            d["strict_two_negative_single_barriers"] > 0 for d in reports),
        "actual_paired_rescues": sum(d["actual_h364_victory"]
                                     and not d["actual_h216_victory"]
                                     for d in reports),
    }, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
