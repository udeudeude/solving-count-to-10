"""H283: omniscient full-deck collision-free schedules, NOT playable policies.

Proof by regularizing the seat/rank bipartite multigraph and decomposing
into perfect matchings. The planner sees all original hands, so is an
OFFLINE existence certificate, never a live no-communication strategy.
"""
from collections import Counter
from itertools import permutations
from random import Random
import argparse
import json
from game import deal, play
from final_round_reservation import independent_replay

SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}
STARTS = {p: (2026283300 + 100000*p, 2026284300 + 100000*p)
          for p in (4, 5, 6)}


def perfect_matching(rows, pinned=None):
    """One matching covering all 10 left and 10 right vertices."""
    allocated = [-1] * 11  # rank -> seat, index 0 unused
    if pinned is not None:
        seat, rank = pinned
        assert rows[seat][rank] > 0
        allocated[rank] = seat

    def augment(seat, visited):
        for rank in range(1, 11):
            if rows[seat][rank] == 0 or rank in visited:
                continue
            visited.add(rank)
            incumbent = allocated[rank]
            if incumbent < 0 or (
                    (pinned is None or incumbent != pinned[0])
                    and augment(incumbent, visited)):
                allocated[rank] = seat
                return True
        return False

    for seat in range(10):
        if pinned is not None and seat == pinned[0]:
            continue
        if not augment(seat, set()):
            raise AssertionError("regular bipartite graph lacked matching")
    result = [-1] * 10
    for rank in range(1, 11):
        result[allocated[rank]] = rank
    assert sorted(result) == list(range(1, 11))
    return result


def collision_free_certificate(hands):
    """Complete physical schedule: no repeated rank in ANY round; 1 in r1.

    The entire input is available ONLY to retrospective research auditor.
    """
    p = len(hands)
    if p not in SIZES or tuple(map(len, hands)) != SIZES[p]:
        raise ValueError("original FOUR/FIVE/SIX one-card sizes required")
    if Counter(v for h in hands for v in h) != Counter({v: 3 for v in range(1, 11)}):
        raise ValueError("must partition the original thirty physical cards")
    residual = [list(h) for h in hands]
    ending = None
    if p == 4:
        # Put distinct non-one cards at the two long seats in round 8.
        a = next(v for v in residual[0] if v != 1)
        b = next(v for v in residual[1] if v != 1 and v != a)
        residual[0].remove(a)
        residual[1].remove(b)
        ending = (a, b)
    degree = len(residual[0])
    assert all(len(h) == degree for h in residual)
    rows = [Counter(h) for h in residual]
    rows += [Counter() for _ in range(10-p)]
    deficit = {v: degree - sum(row[v] for row in rows)
               for v in range(1, 11)}
    for seat in range(p, 10):
        remaining = degree
        for rank in range(1, 11):
            extra = min(remaining, deficit[rank])
            rows[seat][rank] += extra
            deficit[rank] -= extra
            remaining -= extra
        assert remaining == 0
    assert not any(deficit.values())
    assert all(sum(row.values()) == degree for row in rows)
    assert all(sum(row[v] for row in rows) == degree for v in range(1, 11))

    orders = [[] for _ in range(p)]
    for round_number in range(degree):
        if round_number == 0:
            holder = next(s for s in range(p) if rows[s][1])
            chosen = perfect_matching(rows, pinned=(holder, 1))
        else:
            chosen = perfect_matching(rows)
        for seat, rank in enumerate(chosen):
            assert rows[seat][rank] > 0
            rows[seat][rank] -= 1
            if seat < p:
                orders[seat].append(rank)
        remainder = degree-round_number-1
        assert all(sum(row.values()) == remainder for row in rows)
        assert all(sum(row[v] for row in rows) == remainder for v in range(1, 11))
    if ending is not None:
        orders[0].append(ending[0])
        orders[1].append(ending[1])
    result = tuple(tuple(order) for order in orders)
    assert all(Counter(a) == Counter(b) for a, b in zip(result, hands))
    assert 1 in (order[0] for order in result)
    for t in range(max(map(len, result))):
        values = [order[t] for order in result if t < len(order)]
        assert len(values) == len(set(values))
    return result


def evaluate_order(orders):
    """Physically valid collision-free schedule: final target, not a win claim."""
    target = 1
    for t in range(max(map(len, orders))):
        counts = Counter(order[t] for order in orders if t < len(order))
        while target <= 10 and counts[target] == 1:
            target += 1
        if target > 10:
            break
    return target


def best_round_permutation(orders):
    """After-deal CENTRALIZED oracle: permute one frozen factorization only."""
    p = len(orders)
    first_rounds = 7 if p == 4 else (30 // p)
    best = (0, -1, None)
    for perm in permutations(range(first_rounds)):
        reordered = tuple(tuple(row[t] for t in perm) +
                          (tuple(row[first_rounds:]) if p == 4 else ())
                          for row in orders)
        target = evaluate_order(reordered)
        if target > best[1]:
            best = (reordered, target, perm)
        if target == 11:
            break
    return best


def cohort(players, start, n=1000):
    if players not in STARTS or start not in STARTS[players] or not 1 <= n <= 1000:
        raise ValueError("only preregistered primary-standard H283 cohorts")
    outcomes = Counter()
    witness = {}
    for k in range(n):
        seed = start+k
        hands = deal(players, Random(seed))
        original = collision_free_certificate(hands)
        original_target = evaluate_order(original)
        permuted, target, perm = best_round_permutation(original)
        # All 30 physical cards and public one-per-active-seat actions are
        # independently replayed via original game engine. The policy below
        # is deliberately UNPLAYABLE: orders were computed using ALL hands.
        def retrospective(hand, current_target, history, seat, rng):
            return permuted[seat][len(history)]
        actual_won, trace = play(hands, retrospective, Random(seed+10000000),
                                 trace=True, cards_per_turn=1)
        assert (independent_replay(hands, trace) > 10) == actual_won
        assert (target == 11) == actual_won
        assert target == trace[-1][2]
        outcomes["games"] += 1
        outcomes["first_round_one"] += int(original[0][0] == 1 or
                                          any(a[0] == 1 for a in original))
        outcomes["fixed_factorization_wins"] += int(original_target == 11)
        outcomes["permuted_oracle_wins"] += int(actual_won)
        outcomes[f"best_target_{target}"] += 1
        if not actual_won:
            witness.setdefault("first_unsolved", {"seed": seed, "hands": hands,
                "orders": permuted, "target": target, "permutation": perm})
        if actual_won:
            witness.setdefault("first_winning", {"seed": seed, "orders": permuted})
    result = {"players": players, "start": start, "n": n,
              "counts": dict(sorted(outcomes.items())),
              "witnesses": witness,
              "classification": "omniscient post-deal schedule, not legal live strategy"}
    print("H283_COMPLETE", json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4,5,6))
    parser.add_argument("start", type=int)
    parser.add_argument("n", nargs="?", type=int, default=1000)
    a = parser.parse_args()
    cohort(a.players, a.start, a.n)
