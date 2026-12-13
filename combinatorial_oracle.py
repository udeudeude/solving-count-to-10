"""Pure-standard-library exact OFFLINE omniscient scheduler for Count to 10.

This is NOT a legal player strategy: it inspects all initially dealt hands.
Unlike the integer-program oracle, it needs no external numerical packages.

THEOREM (counting-event/matching decomposition):
A fixed deal is omnisciently winnable by round d if and only if there exist
(1) for each value 1..10, an initial holder and a designated counting round
not later than d, with nondecreasing rounds in value and no player assigned
two counting numbers in the same round; and
(2) for each player, a perfect matching of their remaining card copies to
their remaining mandatory play-round slots, with a copy of value v forbidden
from the designated counting round of v.

Necessity: take the unique play that actually advanced the public target at
each value. Every other played copy must avoid its counting round.
Sufficiency: all designated events are uncollided in numerical order.
Any other early unique plays can only advance the target earlier, never
invalidate the planned count. All thirty cards are played in the matching.

The outer search is exhaustive if node_budget=None. An exhausted finite
budget means UNKNOWN, never 'impossible'. The counting-only relaxation
supplies a rigorous earliest possible deadline to begin searching.
"""
from collections import Counter
from counting_relaxation import relaxed_counting_bound


class _BudgetReached(Exception):
    pass


def _fill_from_counting_events(hands, events):
    n = len(hands)
    remaining = [Counter(hand) for hand in hands]
    rows = [[None] * len(hand) for hand in hands]
    designated = {value: r for value, player, r in events}

    for value, player, r in events:
        if r > len(rows[player]) or rows[player][r-1] is not None:
            return None
        if remaining[player][value] < 1:
            return None
        remaining[player][value] -= 1
        rows[player][r-1] = value

    # Each seat's completion matching is independent once designated
    # unique counting events are fixed. Parallel card copies are retained.
    for player in range(n):
        available = list(remaining[player].elements())
        free = [r for r in range(1, len(rows[player]) + 1)
                if rows[player][r-1] is None]
        if len(free) != len(available):
            return None
        assigned = {}

        def augment(card_index, visited):
            for r in free:
                if r == designated[available[card_index]] or r in visited:
                    continue
                visited.add(r)
                if r not in assigned or augment(assigned[r], visited):
                    assigned[r] = card_index
                    return True
            return False

        for index in range(len(available)):
            if not augment(index, set()):
                return None
        for r, index in assigned.items():
            rows[player][r-1] = available[index]

    rounds = max(map(len, hands))
    schedule = tuple(tuple(rows[p][r] for p in range(n)
                           if r < len(rows[p])) for r in range(rounds))
    # Independent count-forward and card-conservation audit.
    if Counter(v for reveal in schedule for v in reveal) != Counter({
            v: 3 for v in range(1, 11)}):
        raise AssertionError("lost or duplicated cards in matching")
    target = 1
    # A FOUR extension schedules the two unplayed long-seat cards only
    # as bookkeeping, never as a possible eighth counting round.
    legal_rounds = min(map(len, hands)) if n == 4 else max(map(len, hands))
    for reveal in schedule[:legal_rounds]:
        counts = Counter(reveal)
        while target <= 10 and counts[target] == 1:
            target += 1
    if target != 11:
        raise AssertionError("matching falsely claimed a win")
    return schedule


def exact_matching_plan(hands, node_budget=200000):
    """Return (status, schedule, earliest_round, search_nodes).

    status True: independently checked winning schedule, depth PROVED
    minimal; False: exhaustive impossibility; None: incomplete due to a
    search budget. Full enumeration covers both counted players and timings.
    """
    minimum, _ = relaxed_counting_bound(hands)
    n = len(hands)
    last_round = min(map(len, hands)) if n == 4 else max(map(len, hands))
    owners = [tuple(p for p, h in enumerate(hands) if value in h)
              for value in range(1, 11)]
    nodes = 0

    def search(value, last_counted, events, deadline):
        nonlocal nodes
        nodes += 1
        if node_budget is not None and nodes > node_budget:
            raise _BudgetReached
        if value == 11:
            return _fill_from_counting_events(hands, events)
        current = max(last_counted)
        for p in owners[value-1]:
            first = max(current, last_counted[p] + 1)
            for r in range(first, min(deadline, len(hands[p])) + 1):
                updated = list(last_counted)
                updated[p] = r
                candidate = search(value + 1, tuple(updated),
                                   events + ((value, p, r),), deadline)
                if candidate is not None:
                    return candidate
        return None

    try:
        for deadline in range(minimum, last_round + 1):
            schedule = search(1, (0,) * n, (), deadline)
            if schedule is not None:
                # Verify the earliest WIN (not merely the scheduler's own
                # designated events) occurs by the proven deadline.
                target = 1
                for reveal in schedule[:deadline]:
                    counts = Counter(reveal)
                    while target <= 10 and counts[target] == 1:
                        target += 1
                if target != 11:
                    raise AssertionError("deadline certificate invalid")
                return True, schedule, deadline, nodes
    except _BudgetReached:
        return None, None, None, nodes
    return False, None, None, nodes
