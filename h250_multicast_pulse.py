"""H250: all-seat authenticated one-sided signals, ORIGINAL STANDARD census.

Every audited action is a private-hand/public-target-only action. This is a
retrospective local comparison with other rounds NOT replayed under the changed
opening, and cannot estimate actual challenger victories.
"""
import argparse
import json
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h245_one_round_channel import SIZES, advance, remaining_after
from h249_one_sided_pulse import pulse_action

STARTS = {4: (1753600000, 1754600000),
          5: (1753700000, 1754700000),
          6: (1753800000, 1754800000)}
GAMES = {4: 300, 5: 300, 6: 400}


def multicast_action(own, target, incumbent, mode):
    """Full: every eligible sender emits 1. Passive: only incumbent 1s do.

    Every visible 1 from an eligible actor is a true private current-target
    certificate. A non-holder must suppress their otherwise public rank 1.
    """
    if mode not in ("full", "passive"):
        raise ValueError(mode)
    if target < 3 or incumbent not in own:
        raise ValueError("invalid one-round candidate")
    if mode == "full":
        return pulse_action(own, target, incumbent, int(target in own))
    if incumbent != 1 or target in own:
        return incumbent
    return pulse_action(own, target, incumbent, 0)


def reference_exact(players, copies):
    """Policy-blind exact uniform remaining slots; not champion posterior.

    Fix two residual physical rank-1 cards and k residual rank-t copies.
    Count all disjoint assignments to player slots, allowing 0/1/2 emitters.
    """
    if players not in SIZES or copies not in (1, 2, 3):
        raise ValueError("unsupported model")
    labels = tuple(i for i, s in enumerate(SIZES[players])
                   for _ in range(s-1))
    N = len(labels)
    bins = Counter()
    fixed = 0
    for ones in combinations(range(N), 2):
        seats1 = {labels[x] for x in ones}
        others = [x for x in range(N) if x not in ones]
        for targets in combinations(others, copies):
            qualified = seats1.intersection(labels[x] for x in targets)
            bins[len(qualified)] += 1
            fixed += int(0 in qualified)
    total = comb(N, 2) * comb(N-2, copies)
    assert sum(bins.values()) == total
    # Independent inclusion-exclusion formula for fixed seat 0.
    m = SIZES[players][0] - 1
    fixed_formula = (1 - comb(N-m, 2)/comb(N, 2)
                       - comb(N-m, copies)/comb(N, copies)
                       + comb(N-m, 2)*comb(N-m-2, copies) /
                         (comb(N, 2)*comb(N-2, copies)))
    assert abs(fixed/total - fixed_formula) < 1e-12
    assert bins[3] == 0  # Just two remaining rank-1 cards.
    return dict(players=players, remaining_target_copies=copies,
                exact_worlds=total, none=bins[0], one=bins[1],
                two=bins[2], any_rate=(total-bins[0])/total,
                fixed_rate=fixed/total,
                availability_multiplier=((total-bins[0])/fixed
                                         if fixed else 0))


def inspect(players, hands, won, history):
    """Inspect only incumbent originals, with simultaneous one-round swaps."""
    stats = Counter(games=1, champion_wins=int(won))
    first = {}
    if tuple(map(len, hands)) != SIZES[players]:
        raise AssertionError("not original STANDARD seat sizes")
    if Counter(v for h in hands for v in h) != Counter({v: 3 for v in range(1, 11)}):
        raise AssertionError("not the original physical 30")
    if bool(independent_replay(hands, history) > 10) != bool(won):
        raise AssertionError("independent original replay disagrees")
    for r, (before, row, after) in enumerate(history):
        active = tuple(i for i, hand in enumerate(hands) if len(hand) > r)
        if tuple(i for i, _ in row) != active:
            raise AssertionError("one attributable public card per active seat")
        if advance(before, (v for _, v in row)) != after:
            raise AssertionError("independent count advance disagrees")
    if len(history) < 2 or history[1][0] < 3:
        return stats, first
    t, row, original_after = history[1]
    own = remaining_after(hands, history[:1])
    if len(row) != players:
        raise AssertionError("all STANDARD seats active on round one")
    stats["qualified"] += 1
    rows = {}
    for mode in ("full", "passive"):
        proposed = []
        emitters = []
        forced_useful = 0
        postponed_target = 0
        changed = 0
        for seat, baseline in row:
            hand = own[seat]
            action = multicast_action(hand, t, baseline, mode)
            assert action in hand
            if action == 1:
                assert t in hand, "false-positive authenticated certificate"
                emitters.append(seat)
            forced_useful += int(baseline < t <= action)
            postponed_target += int(baseline == t and action == 1)
            changed += int(baseline != action)
            proposed.append((seat, action))
        if len(emitters) > 2:
            raise AssertionError("more emitters than two surviving rank ones")
        rows[mode] = tuple(proposed)
        after = advance(t, (v for _, v in proposed))
        stats[mode+"_positive_seats"] += len(emitters)
        stats[mode+"_any"] += int(bool(emitters))
        stats[mode+"_two_emitters"] += int(len(emitters) == 2)
        stats[mode+"_forced_useful"] += forced_useful
        stats[mode+"_postponed_target"] += postponed_target
        stats[mode+"_changed_actions"] += changed
        stats[mode+"_changed_target"] += int(after != original_after)
        stats[mode+"_advanced_more"] += int(after > original_after)
        stats[mode+"_advanced_less"] += int(after < original_after)
        if emitters and not won:
            stats[mode+"_positive_in_losses"] += 1
        if emitters and won:
            stats[mode+"_positive_in_wins"] += 1
        if emitters:
            first.setdefault(mode+"_signal", dict(target=t,
                emitters=emitters, baseline=list(row), changed=list(proposed)))
        if after < original_after:
            first.setdefault(mode+"_target_harm", dict(target=t,
                original_after=original_after, changed_after=after,
                baseline=list(row), changed=list(proposed)))
    # A passive pulse never changes an eligible actor's incumbent selection.
    for seat, baseline in row:
        if t in own[seat]:
            assert dict(rows["passive"])[seat] == baseline
    # Full mode emits on every physically eligible seat; passive is subset.
    eligible = [seat for seat, _ in row
                if 1 in own[seat] and t in own[seat]]
    full_emit = [seat for seat, action in rows["full"] if action == 1]
    passive_emit = [seat for seat, action in rows["passive"] if action == 1]
    assert full_emit == eligible and set(passive_emit).issubset(eligible)
    stats["fixed_seat_eligible"] += int(0 in eligible)
    return stats, first


def cohort(players, start, games):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES[players]:
        raise ValueError("unregistered cohort")
    totals = Counter()
    witnesses = {}
    for k in range(games):
        seed = start + k
        hands = deal(players, Random(seed))
        won, history = play(hands, champion_standard(players),
                            Random(seed+10_000_000), trace=True,
                            cards_per_turn=1)
        counts, first = inspect(players, hands, won, history)
        totals.update(counts)
        for name, item in first.items():
            witnesses.setdefault(name, dict(seed=seed, **item))
        if (k+1) % 50 == 0:
            print("H250_PROGRESS", players, start, k+1, flush=True)
    assert totals["games"] == games
    assert totals["full_any"] >= totals["passive_any"]
    result = dict(players=players, start=start, games=games,
                  counts=dict(sorted(totals.items())),
                  witnesses=witnesses)
    print("H250_COMPLETE "+json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("games", type=int)
    a = p.parse_args()
    cohort(a.players, a.start, a.games)
