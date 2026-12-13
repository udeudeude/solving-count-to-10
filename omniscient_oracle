"""Exact perfect-information feasibility for STANDARD Count to 10 (4/5/6 players).

OFFLINE ORACLE ONLY: it sees all private hands and must never be used as a
human-playable protocol. The goal is to separate intrinsically impossible
deals from coordination/information failures. Requires scipy and numpy.

The integer program selects one card for every active player in every round
and, for each number 1..10, one round when it is uniquely revealed. These
chosen counting rounds must be nondecreasing in number. This is necessary
and sufficient for eventual success under omniscient simultaneous scheduling.
A mixed integer solver status 'unknown' is NOT evidence of impossibility.

Reproduce: python omniscient_oracle.py --sample 80
"""
from collections import Counter
from random import Random
from time import monotonic

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix


def shuffled_hands(players, seed):
    deck = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::players] for i in range(players)]


def independent_replay(hands, schedule):
    """Independent public-reveal auditor; returns target and validates cards."""
    remaining = [Counter(h) for h in hands]
    target = 1
    legal_rounds = min(map(len, hands)) if len(hands) == 4 else max(map(len, hands))
    for r, revealed in enumerate(schedule):
        active = [p for p, h in enumerate(hands) if r < len(h)]
        if len(active) != len(revealed):
            raise AssertionError("incorrect number of active players")
        for player, value in zip(active, revealed):
            if remaining[player][value] < 1:
                raise AssertionError("used unavailable card")
            remaining[player][value] -= 1
        if r >= legal_rounds:
            continue  # FOUR's extra long-seat cards never count in the game.
        freq = Counter(revealed)
        while target <= 10 and freq[target] == 1:
            target += 1
    if any(any(h.values()) for h in remaining):
        raise AssertionError("unused cards")
    return target


def omniscient_plan(hands, time_limit=1.0, count_by_round=None):
    """Return (feasible, schedule). feasible: True / False / None (unknown).

    False is a PROVED impossible full-information deal from the integer
    program's infeasibility certificate. True has a checked winning witness.
    count_by_round optionally demands victory within the first k rounds,
    while still scheduling and consuming all thirty cards for auditing.
    This is NOT a decentralized policy.
    """
    players = len(hands)
    if players not in (4, 5, 6):
        raise ValueError("standard oracle supports four, five, or six players")
    if Counter(v for hand in hands for v in hand) != Counter({v: 3 for v in range(1, 11)}):
        raise ValueError("must partition three copies of 1..10")
    if max(map(len, hands)) - min(map(len, hands)) > 1:
        raise ValueError("expected balanced initial deal")
    rounds = max(map(len, hands))  # full 30-card bookkeeping extension
    legal_rounds = min(map(len, hands)) if players == 4 else rounds
    deadline = legal_rounds if count_by_round is None else count_by_round
    if not isinstance(deadline, int) or not 1 <= deadline <= legal_rounds:
        raise ValueError('count_by_round must end within legal simultaneous rounds')
    copies = [Counter(hand) for hand in hands]
    x, counted = {}, {}
    n = 0
    for p in range(players):
        for v in copies[p]:
            for r in range(len(hands[p])):
                x[p, v, r] = n
                n += 1
    for v in range(1, 11):
        for r in range(deadline):
            counted[v, r] = n
            n += 1

    ii, jj, vv, lower, upper = [], [], [], [], []
    def constraint(terms, low, high):
        row = len(lower)
        for col, coefficient in terms:
            ii.append(row)
            jj.append(col)
            vv.append(coefficient)
        lower.append(low)
        upper.append(high)

    # Each still-active player plays exactly one card per round and
    # each original card is used exactly once in the complete schedule.
    for p in range(players):
        for r in range(len(hands[p])):
            constraint(((x[p, v, r], 1) for v in copies[p]), 1, 1)
        for v, multiplicity in copies[p].items():
            constraint(((x[p, v, r], 1) for r in range(len(hands[p]))),
                       multiplicity, multiplicity)

    # A unique, designated counting round for every required number.
    for v in range(1, 11):
        constraint(((counted[v, r], 1) for r in range(deadline)), 1, 1)
    # Prefix inequalities encode nondecreasing counting times. They permit
    # several consecutive numbers to count in the SAME simultaneous reveal.
    for v in range(1, 10):
        for r in range(deadline):
            terms = [(counted[v, t], 1) for t in range(r + 1)]
            terms += [(counted[v + 1, t], -1) for t in range(r + 1)]
            constraint(terms, 0, np.inf)

    # If this value counts this round, exactly ONE player reveals it.
    # If it does not count, zero to all players may reveal it.
    for v in range(1, 11):
        for r in range(deadline):
            plays = [(x[p, v, r], 1) for p in range(players) if (p, v, r) in x]
            constraint(plays + [(counted[v, r], -1)], 0, np.inf)
            constraint(plays + [(counted[v, r], players - 1)], -np.inf, players)

    matrix = coo_matrix((np.array(vv, dtype=float), (ii, jj)),
                        shape=(len(lower), n)).tocsr()
    result = milp(np.zeros(n), integrality=np.ones(n),
                  bounds=Bounds(0, 1),
                  constraints=LinearConstraint(matrix, lower, upper),
                  options={"time_limit": time_limit, "mip_rel_gap": 0})
    if result.status == 2:
        return False, None
    if result.x is None:
        return None, None
    plan = []
    for r in range(rounds):
        round_plays = []
        for p in range(players):
            if r < len(hands[p]):
                selected = [v for v in copies[p] if result.x[x[p, v, r]] > 0.5]
                if len(selected) != 1:
                    raise AssertionError("invalid oracle solution")
                round_plays.append(selected[0])
        plan.append(tuple(round_plays))
    if independent_replay(hands, plan) != 11:
        raise AssertionError('oracle constructed a nonwinning schedule')
    # Independent check that the prefix truly wins by the requested deadline.
    target = 1
    for reveal in plan[:deadline]:
        freq = Counter(reveal)
        while target <= 10 and freq[target] == 1:
            target += 1
    if target != 11:
        raise AssertionError('oracle deadline witness finishes too late')
    return True, tuple(plan)


def benchmark(sample=80, start=99000000, time_limit=1.0):
    for players in (4, 5, 6):
        begin = monotonic()
        counts = Counter()
        first_counterexample = None
        for seed in range(start, start + sample):
            hands = shuffled_hands(players, seed)
            status, _ = omniscient_plan(hands, time_limit=time_limit)
            label = {True: "feasible", False: "proved_impossible", None: "unknown"}[status]
            counts[label] += 1
            if status is False and first_counterexample is None:
                first_counterexample = (seed, hands)
        print("FULL_INFORMATION", players, "seeds", start, start + sample - 1,
              "counts", dict(counts), "seconds", round(monotonic() - begin, 3),
              "first_impossible", first_counterexample, flush=True)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", type=int, default=80)
    parser.add_argument("--start", type=int, default=99000000)
    parser.add_argument("--time-limit", type=float, default=1.0)
    args = parser.parse_args()
    benchmark(args.sample, args.start, args.time_limit)
