"""H562: universal collision-free full-row construction for 4/5/6 STANDARD.

This is an after-deal OPEN-HANDS ORACLE, not a playable private-hand policy.
An integer lower-bound flow gives one card per seat per row and at most one
card per rank in each row, for EVERY possible legal physical deal. A tiny
subset dynamic program then selects the best permutation of those rows.
The flow theorem is unconditional; winning after reordering is measured.
"""
from collections import Counter
from random import Random
from h560_six_universal_flow import Dinic
from game import deal

STARTS = {4: 20415100000, 5: 20415200000, 6: 20415300000}
DEVELOPMENT_GAMES = 2000


def rainbow_row(hands, t):
    """Choose one card per seat and at most one per rank, preserving invariants."""
    n = len(hands)
    assert n in (4, 5, 6) and t > 0
    assert all(sum(h.values()) == t for h in hands)
    assert all(sum(h[r] for h in hands) <= t for r in range(1, 11))
    source, sink = 0, n + 11
    super_source, super_sink = sink + 1, sink + 2
    network = Dinic(super_sink + 1)
    demand = [0] * (sink + 1)
    choice = {}

    def add(u, v, lower, upper, key=None):
        assert 0 <= lower <= upper
        arc = network.add(u, v, upper - lower)
        demand[u] -= lower
        demand[v] += lower
        if key is not None:
            choice[key] = (arc, upper - lower)

    for s, hand in enumerate(hands):
        add(source, 1 + s, 1, 1)
        for r in range(1, 11):
            if hand[r]:
                add(1 + s, 1 + n + r - 1, 0, 1, (s, r))
    for r in range(1, 11):
        a = sum(h[r] for h in hands)
        add(1 + n + r - 1, sink, a // t, (a + t - 1) // t)
    add(sink, source, n, n)
    total_required = 0
    for v, d in enumerate(demand):
        if d > 0:
            network.add(super_source, v, d)
            total_required += d
        elif d < 0:
            network.add(v, super_sink, -d)
    if network.maxflow(super_source, super_sink) != total_required:
        raise AssertionError("balanced row should always exist by fractional flow")
    row = []
    for s in range(n):
        drawn = [r for r in range(1, 11)
                 if (s, r) in choice
                 and choice[(s, r)][1] - choice[(s, r)][0][1] == 1]
        assert len(drawn) == 1
        row.append(drawn[0])
    assert len(set(row)) == n
    return tuple(row)


def fair_rows(initial):
    """Construct R collision-free full simultaneous rows, including FOUR surplus."""
    n = len(initial)
    if n not in (4, 5, 6):
        raise ValueError("STANDARD count must be 4, 5, or 6")
    expected = (8, 8, 7, 7) if n == 4 else (30 // n,) * n
    assert tuple(map(len, initial)) == expected
    assert Counter(r for h in initial for r in h) == Counter(
        {r: 3 for r in range(1, 11)})
    hand = [Counter(h) for h in initial]
    unused = ()
    if n == 4:
        # The two long seats must leave one physical card each unplayed.
        # This deterministic choice is not optimized against the deal.
        unused = (max(initial[0]), max(initial[1]))
        hand[0][unused[0]] -= 1
        hand[1][unused[1]] -= 1
    rounds = 7 if n == 4 else 30 // n
    rows = []
    for t in range(rounds, 0, -1):
        row = rainbow_row(hand, t)
        rows.append(row)
        for s, r in enumerate(row):
            assert hand[s][r] > 0
            hand[s][r] -= 1
    assert all(not +h for h in hand)
    return tuple(rows), unused


def best_order(rows):
    """Exact optimal row permutation for the fixed collision-free partition."""
    count = len(rows)
    if count not in (5, 6, 7):
        raise ValueError("five, six or seven original full rows required")
    if any(len(set(row)) != len(row) for row in rows):
        raise ValueError("non-rainbow row")
    full = (1 << count) - 1
    best = [-1] * (full + 1)
    parent = [None] * (full + 1)
    best[0] = 1
    sets = [set(row) for row in rows]
    for used in range(full + 1):
        target = best[used]
        if target < 0:
            continue
        for row_index in range(count):
            if (used >> row_index) & 1:
                continue
            next_target = target
            while next_target <= 10 and next_target in sets[row_index]:
                next_target += 1
            next_mask = used | (1 << row_index)
            if next_target > best[next_mask]:
                best[next_mask] = next_target
                parent[next_mask] = (used, row_index)
    order = []
    mask = full
    while mask:
        prev, index = parent[mask]
        order.append(index)
        mask = prev
    order.reverse()
    assert sorted(order) == list(range(count))
    return best[full], tuple(rows[i] for i in order)


def replay_physical(initial, ordered, expected_target, unused):
    remaining = [Counter(h) for h in initial]
    target = 1
    for row in ordered:
        assert len(row) == len(initial) and len(set(row)) == len(row)
        for s, r in enumerate(row):
            assert remaining[s][r] > 0
            remaining[s][r] -= 1
        counts = Counter(row)
        while target <= 10 and counts[target] == 1:
            target += 1
    assert target == expected_target
    if len(initial) == 4:
        assert sum(sum(h.values()) for h in remaining) == 2
        assert remaining[0] == Counter({unused[0]: 1})
        assert remaining[1] == Counter({unused[1]: 1})
        assert all(not +h for h in remaining[2:])
    else:
        assert all(not +h for h in remaining)
    return target


def trial(n, games=DEVELOPMENT_GAMES, start=None):
    if n not in STARTS or not 1 <= games <= DEVELOPMENT_GAMES:
        raise ValueError("frozen 4/5/6 development block only")
    import json
    start = STARTS[n] if start is None else start
    if start != STARTS[n]:
        raise ValueError("do not replace frozen development seeds")
    flags = bytearray(games)
    targets = Counter()
    failures = []
    for i in range(games):
        seed = start + i
        original = deal(n, Random(seed))
        rows, unused = fair_rows(original)
        target, ordered = best_order(rows)
        replay_physical(original, ordered, target, unused)
        flags[i] = int(target > 10)
        targets[target] += 1
        if target != 11 and len(failures) < 8:
            failures.append({"seed": seed, "target": target, "hands": original,
                             "unused": unused, "rows": rows,
                             "best_order": ordered})
    result = {"study": "H562", "players": n, "games": games, "start": start,
              "wins": sum(flags), "target_distribution": dict(sorted(targets.items())),
              "failures": failures, "flags_hex": flags.hex(),
              "permanent_unused_four": True,
              "unconditional_rainbow_flow": True,
              "full_information_aftergame_oracle": True,
              "NOT_a_legal_private_hand_strategy": True,
              "NOT_a_universal_winning_theorem_for_four_or_five": True,
              "no_championship_holdouts": True}
    print("H562_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, required=True, choices=(4, 5, 6))
    parser.add_argument("--games", type=int, default=DEVELOPMENT_GAMES)
    args = parser.parse_args()
    trial(args.players, args.games)
