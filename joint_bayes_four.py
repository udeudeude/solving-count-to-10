"""Public two-seat Bayesian endgame coordination for four-player Count to 10.

After six mandatory rounds, hands are 2,2,1,1. Everyone independently
constructs the SAME contingent plan from the six-round PUBLIC transcript:
enumerate physically weighted remaining allocations consistent with the
preagreed FreeAbsence strategy in all six earlier rounds, then optimize a
mapping from each possible local two-card hand of seats 0 and 1 to one card.

Only the public transcript enters plan construction; live hands are consulted
solely to look up each player's permitted action. Coordinate ascent starts
from the old policy and cannot lower its conditional expected team success,
but need not find a globally optimal joint policy. Computer-assisted.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from free_absence import FreeAbsence


def compatible(base, remaining, history, seat):
    previous = tuple(v for _, moves, _ in history for p, v in moves if p == seat)
    assert len(previous) == 6
    return all(
        base(tuple(remaining) + previous[i:], before, history[:i], seat, Random(0))
        == previous[i]
        for i, (before, _, _) in enumerate(history)
    )


def plan_worlds(history):
    """Publicly compatible 2,2,1,1 residual hands with physical weights."""
    base = FreeAbsence(4, 1, "all")
    played = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3 - played[v] for v in range(1, 11))
    assert sum(residual) == 6
    pool = Counter({v: residual[v-1] for v in range(1, 11) if residual[v-1]})
    pairs = tuple((a, b) for a in pool for b in pool
                  if a <= b and pool[a] >= (2 if a == b else 1))
    allowed = {
        p: tuple(h for h in (pairs if p < 2 else tuple((v,) for v in pool))
                 if compatible(base, h, history, p))
        for p in range(4)
    }

    def take(left, hand):
        other = left.copy()
        weight = 1
        for value, n in Counter(hand).items():
            if other[value] < n:
                return None, 0
            weight *= comb(other[value], n)
            other[value] -= n
        return other, weight

    target = history[-1][2]
    weighted = []
    for h0 in allowed[0]:
        l0, w0 = take(pool, h0)
        if l0 is None:
            continue
        for h1 in allowed[1]:
            l1, w1 = take(l0, h1)
            if l1 is None:
                continue
            for h2 in allowed[2]:
                l2, w2 = take(l1, h2)
                if l2 is None:
                    continue
                for h3 in allowed[3]:
                    l3, w3 = take(l2, h3)
                    if l3 is None or any(l3.values()):
                        continue
                    weight = w0 * w1 * w2 * w3
                    payoff = []
                    for a in h0:
                        for b in h1:
                            fourth = Counter((a, b, h2[0], h3[0]))
                            after = target
                            while after <= 10 and fourth[after] == 1:
                                after += 1
                            if after > 10:
                                payoff.append(1)
                                continue
                            fifth = Counter({v: residual[v-1] - fourth[v]
                                             for v in range(1, 11)})
                            while after <= 10 and fifth[after] == 1:
                                after += 1
                            payoff.append(int(after > 10))
                    assert len(payoff) == 4
                    weighted.append((h0, h1, weight, tuple(payoff)))
    if not weighted:
        raise AssertionError("observed public transcript admits no compatible deal")
    return weighted


@lru_cache(maxsize=4096)
def public_plan(history):
    """Two public hand-contingent maps, audit values, single-seat control."""
    if len(history) != 6:
        raise ValueError("requires public history before round seven")
    worlds = plan_worlds(history)
    base = FreeAbsence(4, 1, "all")
    target = history[-1][2]
    handtypes = {p: sorted(set(w[p] for w in worlds)) for p in (0, 1)}
    mapping = {
        p: {h: h.index(base(h, target, history, p, Random(0)))
            for h in handtypes[p]}
        for p in (0, 1)
    }
    by_hand = {p: defaultdict(list) for p in (0, 1)}
    for h0, h1, weight, payoffs in worlds:
        by_hand[0][h0].append((h0, h1, weight, payoffs))
        by_hand[1][h1].append((h0, h1, weight, payoffs))

    def total():
        return sum(wt * pay[2 * mapping[0][h0] + mapping[1][h1]]
                   for h0, h1, wt, pay in worlds)

    initial = total()
    single_map = None
    for iteration in range(20):
        changed = False
        for seat in (0, 1):
            for hand in handtypes[seat]:
                if hand[0] == hand[1]:
                    continue
                scores = [0, 0]
                for h0, h1, weight, pay in by_hand[seat][hand]:
                    other = mapping[1-seat][h1 if seat == 0 else h0]
                    scores[0] += weight * pay[other if seat == 0 else 2 * other]
                    scores[1] += weight * pay[2 + other if seat == 0 else 2 * other + 1]
                if scores[0] == scores[1]:
                    continue
                choose = 0 if scores[0] > scores[1] else 1
                if choose != mapping[seat][hand]:
                    mapping[seat][hand] = choose
                    changed = True
            if iteration == 0 and seat == 0:
                single_map = dict(mapping[0])
        if not changed:
            break
    final = total()
    assert final >= initial
    return ({p: {h: h[index] for h, index in mapping[p].items()}
             for p in (0, 1)},
            (initial, final, sum(w for _, _, w, _ in worlds), iteration + 1),
            {h: h[index] for h, index in single_map.items()})


@dataclass(frozen=True)
class JointFour:
    base: object

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 6 or player not in (0, 1) or len(hand) != 2 or hand[0] == hand[1]:
            return old
        return public_plan(history)[0][player].get(tuple(sorted(hand)), old)


@dataclass(frozen=True)
class OneSeatControl:
    base: object

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 6 or player != 0 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        return public_plan(history)[2].get(tuple(sorted(hand)), old)


def cohort(start, n):
    base = FreeAbsence(4, 1, "all")
    policies = {"public_absence": base,
                "one_seat": OneSeatControl(base),
                "joint": JointFour(base)}
    result = {name: bytearray(n) for name in policies}
    for i in range(n):
        hands = deal(4, Random(start+i))
        for name, policy in policies.items():
            result[name][i] = play(hands, policy, Random(start+i+10000000))
    a, b = result["joint"], result["one_seat"]
    print("COHORT", start, n, {name: sum(v) for name, v in result.items()},
          "joint_rescues", sum(x and not y for x, y in zip(a, b)),
          "joint_regressions", sum(y and not x for x, y in zip(a, b)),
          "regression_seed", next((start+i for i, (x, y) in enumerate(zip(a, b))
                                  if y and not x), None), flush=True)
    return result


if __name__ == "__main__":
    for start in (91400000, 91500000):
        cohort(start, 10000)
