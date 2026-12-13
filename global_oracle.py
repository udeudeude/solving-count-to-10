"""Perfect-information Count to 10 feasibility oracle. NOT a legal player policy.

Mixed-integer program: x[p,r,v] selects seat p's card in round r;
y[v,r] marks a round in which value v is uniquely revealed and counted.
Counted rounds must be nondecreasing. A solver time limit is UNKNOWN, not
proof of impossibility. Returned schedules are independently replayed.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from time import perf_counter
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix


def deal_standard(players, seed):
    deck = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::players] for i in range(players)]


def replay_prefix(rows, max_number=10):
    target = 1
    for row in rows:
        counts = Counter(v for _, v in row)
        while target <= max_number and counts[target] == 1:
            target += 1
    return target > max_number


def replay_schedule(hands, schedule, max_number=10):
    remaining = [Counter(h) for h in hands]
    for row in schedule:
        active = {p for p, h in enumerate(remaining) if sum(h.values())}
        assert {p for p, _ in row} == active
        for p, v in row:
            assert remaining[p][v] > 0
            remaining[p][v] -= 1
    assert all(not any(h.values()) for h in remaining)
    # The last two FOUR cards of the long seats are bookkeeping ONLY.
    # The real game ends after seven full simultaneous four-seat rounds.
    legal_rounds = min(map(len, hands)) if len(hands) == 4 else max(map(len, hands))
    return replay_prefix(schedule[:legal_rounds], max_number)


@dataclass
class OracleResult:
    status: str
    schedule: list | None
    elapsed: float
    status_code: int
    message: str
    completion_round: int | None = None


def solve_oracle(hands, max_number=10, time_limit=5., *,
                 max_win_rounds=None):
    """Exact full-deck feasibility with a potentially restricted finish round.

    Feasible schedules are constructive proofs. Proven MILP infeasibility
    certifies impossibility. Nonterminal solver outcomes are UNKNOWN.
    """
    players = len(hands)
    if players < 1 or max_number < 1:
        raise ValueError("invalid dimensions")
    counts = [Counter(h) for h in hands]
    if {v for h in hands for v in h} != set(range(1, max_number+1)):
        raise ValueError("invalid number universe")
    rounds = max(map(len, hands))  # all original cards scheduled for bookkeeping
    legal_rounds = min(map(len, hands)) if players == 4 else rounds
    if max_win_rounds is None:
        max_win_rounds = legal_rounds
    if not 1 <= max_win_rounds <= legal_rounds:
        raise ValueError("deadline exceeds legal STANDARD play rounds")

    x, y, col = {}, {}, 0
    for p in range(players):
        for r in range(len(hands[p])):
            for v in sorted(counts[p]):
                x[p, r, v] = col
                col += 1
    for v in range(1, max_number+1):
        for r in range(rounds):
            y[v, r] = col
            col += 1

    rows = []
    def add(coeff, lo, hi):
        rows.append((coeff, lo, hi))

    for p in range(players):
        for r in range(len(hands[p])):
            add({x[p,r,v]:1 for v in counts[p]}, 1, 1)
        for v, have in counts[p].items():
            add({x[p,r,v]:1 for r in range(len(hands[p]))}, have, have)

    for v in range(1, max_number+1):
        add({y[v,r]:1 for r in range(rounds)}, 1, 1)
        if v < max_number:
            coeff = {y[v,r]:r for r in range(rounds)}
            coeff.update({y[v+1,r]:-r for r in range(rounds)})
            add(coeff, -np.inf, 0)
        for r in range(rounds):
            if max_win_rounds is not None and r >= max_win_rounds:
                add({y[v,r]:1}, 0, 0)
            seats = [x[p,r,v] for p in range(players) if (p,r,v) in x]
            # y=1 requires exactly one v, y=0 imposes no uniqueness.
            lower = {j:-1 for j in seats}
            lower[y[v,r]] = 1
            add(lower, -np.inf, 0)
            upper = {j:1 for j in seats}
            upper[y[v,r]] = players-1
            add(upper, -np.inf, players)

    matrix = lil_matrix((len(rows), col), dtype=np.float64)
    lo, hi = np.empty(len(rows)), np.empty(len(rows))
    for i,(coeff,lb,ub) in enumerate(rows):
        for j,value in coeff.items():
            matrix[i,j] = value
        lo[i],hi[i] = lb,ub

    begin = perf_counter()
    result = milp(np.zeros(col), integrality=np.ones(col),
                  bounds=Bounds(0,1),
                  constraints=LinearConstraint(matrix.tocsr(),lo,hi),
                  options={"time_limit":time_limit, "mip_rel_gap":0.0})
    elapsed = perf_counter()-begin
    if result.x is not None:
        integral = np.rint(result.x)
        if np.max(abs(result.x-integral)) < 1e-5:
            schedule = []
            for r in range(rounds):
                row = []
                for p in range(players):
                    if r < len(hands[p]):
                        chosen = [v for v in counts[p] if integral[x[p,r,v]] == 1]
                        if len(chosen) != 1:
                            break
                        row.append((p, chosen[0]))
                else:
                    schedule.append(row)
                    continue
                break
            if len(schedule) == rounds and replay_schedule(hands,schedule,max_number):
                completion = next(r for r in range(rounds)
                                  if replay_prefix(schedule[:r+1], max_number))
                return OracleResult("feasible",schedule,elapsed,
                                    result.status,result.message,completion)
    if result.status == 2:
        return OracleResult("impossible",None,elapsed,result.status,result.message)
    return OracleResult("unknown",None,elapsed,result.status,result.message)


def batch(players, first_seed, count, rounds=None, time_limit=2.):
    from collections import Counter
    tally, examples, seconds = Counter(), {}, 0.
    for seed in range(first_seed, first_seed+count):
        hands = deal_standard(players,seed)
        value = solve_oracle(hands,time_limit=time_limit,max_win_rounds=rounds)
        tally[value.status] += 1
        examples.setdefault(value.status,seed)
        seconds += value.elapsed
    print("GLOBAL_ORACLE",players,"seed",first_seed,"deals",count,
          "deadline",rounds,"outcomes",dict(tally),
          "first",examples,"solver_seconds",round(seconds,2),flush=True)
    return tally


if __name__ == "__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--deadline",type=int,default=None)
    parser.add_argument("--limit",type=float,default=2.)
    args=parser.parse_args()
    batch(args.players,args.start,args.count,args.deadline,args.limit)
