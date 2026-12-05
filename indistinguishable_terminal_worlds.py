"""Exact FIVE/SIX private-information obstruction; not a playable policy.

Two valid deals can have identical attributable public plays and identical
private observations for seat zero, yet demand opposite penultimate actions.
The exhaustive conditional census gives an upper bound with only seat zero
information-limited and every other seat unrealistically omniscient.
"""
from collections import Counter
from itertools import product
from math import comb, factorial

WITNESSES = {
    5: (
        ((5, 8), (7, 5), (8, 6), (3, 10), (4, 9)),
        ((5, 8), (7, 8), (9, 6), (5, 3), (4, 10)),
    ),
    6: (
        ((4, 7), (8, 6), (3, 9), (7, 7), (10, 5), (5, 4)),
        ((4, 7), (7, 3), (10, 7), (5, 5), (9, 8), (6, 4)),
    ),
}


def advance(target, revealed):
    counts = Counter(revealed)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def terminal_winners(residual, target):
    """Independent exhaustive scorer; never called inside a playing policy."""
    n = len(residual)
    if n not in (5, 6) or not all(len(h) == 2 for h in residual):
        raise ValueError("FIVE/SIX two-card terminal state required")
    winners = []
    for bits in product((0, 1), repeat=n):
        now = [h[bits[i]] for i, h in enumerate(residual)]
        later = [h[1-bits[i]] for i, h in enumerate(residual)]
        after = advance(target, now)
        if after == 11 or advance(after, later) == 11:
            winners.append(bits)
    return tuple(winners)


def common_public_prefix(players):
    """Identical legal attributable opening in both constructed worlds.

    First round shows one 1, one 2, and TWO 3s: exactly 1,2 count.
    Remaining early rounds show no 3; target remains 3. Every scheduled
    seat-specific card is present in both original deals.
    """
    if players not in WITNESSES:
        raise ValueError(players)
    first, second = WITNESSES[players]
    assert Counter(v for h in first for v in h) == Counter(
        v for h in second for v in h)
    used = Counter(v for h in first for v in h)
    pool = Counter({v: 3 for v in range(1, 11)}) - used
    # Arrange for seat 1's next TWO scheduled plays to be distinct
    # OBSOLETE numbers 1 and 2 once the public target has reached 3.
    # Reordering them broadcasts a timing bit without affecting progress.
    first_round = [1, 4, 2, 3, 3] + ([5] if players == 6 else [])
    rounds = 30 // players - 2
    slots = [[None] * players for _ in range(rounds)]
    slots[0][:] = first_round
    slots[1][1] = 1
    slots[2][1] = 2
    if players == 5:
        slots[3][1] = 9  # Preserve 5/8 marker exclusivity for seat 1.
    for row in slots:
        for v in row:
            if v is not None:
                pool[v] -= 1
                assert pool[v] >= 0
    remain = iter(list(pool.elements()))
    for row in slots:
        for seat in range(players):
            if row[seat] is None:
                row[seat] = next(remain)
    opening = [v for row in slots for v in row]
    assert len(opening) == rounds * players
    history = []
    target = 1
    for k in range(rounds):
        block = opening[k*players:(k+1)*players]
        before = target
        target = advance(target, block)
        history.append((before, tuple(enumerate(block)), target))
    assert target == 3
    return tuple(history)


def physical_initial_hands(players, world):
    """Outside auditor: form complete physical deals with the common prefix."""
    history = common_public_prefix(players)
    hands = [list(pair) for pair in world]
    for _, moves, _ in history:
        for seat, value in moves:
            hands[seat].insert(0, value)
    assert Counter(v for h in hands for v in h) == Counter(
        {v: 3 for v in range(1, 11)})
    return tuple(tuple(h) for h in hands)


def certified_conflict(players):
    """Exact physical witness and opposite seat-zero winning requirements."""
    worlds = WITNESSES[players]
    public = common_public_prefix(players)
    assert worlds[0][0] == worlds[1][0]
    assert all(Counter(v for h in world for v in h) ==
               Counter(v for h in worlds[0] for v in h) for world in worlds)
    options = tuple(terminal_winners(w, 3) for w in worlds)
    assert all(options)
    required = tuple(frozenset(bits[0] for bits in winners)
                     for winners in options)
    assert required == (frozenset({1}), frozenset({0}))
    return public, options, required


def conditional_focal_ceiling(players):
    """Exact physical-copy posterior and information-constrained upper bound.

    The focal seat sees the fixed public history and its same pair across
    every compatible allocation. Every OTHER seat is generously allowed to
    coordinate omnisciently after the focal seat precommits to one action.
    Neither this audit nor its upper bound is a playable team protocol.
    """
    worlds = WITNESSES[players]
    focal = worlds[0][0]
    pool = Counter(v for h in worlds[0][1:] for v in h)
    stats = Counter()
    active = [focal]

    def visit(left, seat, mass):
        if seat == players:
            assert not any(left.values())
            options = terminal_winners(active, 3)
            choices = {bits[0] for bits in options}
            if not choices:
                label = "none"
            elif len(choices) == 2:
                label = "both"
            else:
                label = "only_" + str(next(iter(choices)))
            stats[label] += mass
            stats["distinct_worlds"] += 1
            return
        values = sorted(k for k in left if left[k] > 0)
        for i, a in enumerate(values):
            for b in values[i:]:
                if a == b and left[a] < 2:
                    continue
                ways = comb(left[a], 2) if a == b else left[a] * left[b]
                new = left.copy()
                new[a] -= 1
                new[b] -= 1
                active.append((a, b))
                visit(new, seat + 1, mass * ways)
                active.pop()

    visit(pool, 1, 1)
    total = factorial(2 * (players-1)) // 2**(players-1)
    assert sum(stats[x] for x in ("none", "both", "only_0", "only_1")) == total
    oracle = total - stats["none"]
    capped = stats["both"] + max(stats["only_0"], stats["only_1"])
    gap = oracle - capped
    assert gap == min(stats["only_0"], stats["only_1"])
    return dict(stats), total, oracle, capped, gap



# Mechanism-only, pre-agreed LEGAL signal. No actual opponent private hand enters.
# The same previously scheduled public cards are spent, just in a different
# order, providing a one-bit timestamp code before terminal decisions.
SIGNAL_TERMINAL_VALUES = {
    5: ((8, 5, 6, 3, 4), (5, 8, 6, 3, 4)),
    6: ((7, 6, 3, 7, 5, 4), (4, 3, 7, 5, 8, 6)),
}


def one_bit_signaling_policy(players):
    """A private local marker reorders seat 1's two scheduled public plays.

    In witness A seat 1 has marker 5 (FIVE) or 6 (SIX); it swaps its
    otherwise unnecessary second- and third-round cards. Every other
    player reads that attributed public second-round choice and uses
    a pre-agreed terminal codeword, selecting from ONLY its own hand.
    The fallback is legal on arbitrary deals, but the strategy is only
    established to win the two specific witness worlds, not general games.
    """
    prefix = common_public_prefix(players)
    marker = {5: 5, 6: 6}[players]
    at_second = dict(prefix[1][1])[1]
    at_third = dict(prefix[2][1])[1]
    cutoff = len(prefix)

    def choose(hand, target, history, player, rng):
        rnd = len(history)
        if rnd < cutoff:
            desired = dict(prefix[rnd][1])[player]
            if player == 1 and rnd == 1 and marker in hand:
                desired = at_third
            elif player == 1 and rnd == 2:
                swapped = dict(history[1][1])[1] == at_third
                desired = at_second if swapped else at_third
        elif rnd == cutoff:
            mode = 0 if dict(history[1][1])[1] == at_third else 1
            desired = SIGNAL_TERMINAL_VALUES[players][mode][player]
        else:
            desired = hand[0]
        return desired if desired in hand else min(hand)

    return choose

if __name__ == "__main__":
    for count in (5, 6):
        public, winners, required = certified_conflict(count)
        stats, total, oracle, capped, lost = conditional_focal_ceiling(count)
        print("INDISTINGUISHABLE", count,
              "same_public_rounds", len(public),
              "same_seat0_hand", WITNESSES[count][0][0],
              "world1_winners", winners[0],
              "world2_winners", winners[1],
              "required_seat0_choices", required, flush=True)
        print("ONE_SEAT_INFORMATION_CEILING", count,
              "posterior_mass", total,
              "oracle_mass", oracle,
              "focal_capped_mass", capped,
              "unavoidable_gap_mass", lost,
              "categories", stats, flush=True)
