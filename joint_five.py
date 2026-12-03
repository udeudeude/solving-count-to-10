"""Five-player common-public-belief two-seat team coordination.

The first four rounds follow the established five-player target-first policy.
At the start of round five, each active player can reconstruct the SAME
weighted posterior over all ten remaining physical cards using ONLY the
public transcript. Two publicly designated seats optimize contingent maps
from their *possible private pairs* to fifth-round actions.

This is a Bayesian TEAM strategy: unlike two independent best responses,
each computes the same plan and anticipates the other's deviations. The
other three seats continue the earlier deterministic convention. Every
world used to construct the maps is hypothetical, never the actual unseen
opponents' hands. Last-round play is compulsory.

The coordinator solves only a two-seat conditional problem, not the
five-seat global optimum; coordinate ascent may stop at a local optimum.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from five_exact import five_champion
from game import deal, play


def designated_seats(target, mode):
    if mode == "fixed":
        return (0, 1)
    if mode == "target":
        first = (target - 1) % 5
        return (first, (first + 1) % 5)
    raise ValueError("unknown public seat protocol")


def public_worlds(history, mode="target"):
    """Aggregate weighted possible worlds by the two designated private pairs.

    Each aggregated entry is (h0,h1,weight,(pay00,pay01,pay10,pay11)),
    where every payoff already includes physical-card multiplicities and
    the three baseline players' fifth-round actions. No actual hand is read.
    """
    if len(history) != 4:
        raise ValueError("requires four completed five-player rounds")
    base = five_champion()
    target = history[-1][2]
    chosen = designated_seats(target, mode)
    played = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3 - played[v] for v in range(1, 11))
    if min(residual) < 0 or sum(residual) != 10:
        raise ValueError("invalid public history")
    # The public transcript already proves defeat when a still-needed
    # number has no surviving copy. No posterior computation is necessary.
    if any(residual[v - 1] == 0 for v in range(target, 11)):
        return chosen, [], 0
    pair_pool = [v for v in range(1, 11) for _ in range(residual[v - 1])]
    pairs = candidate_pairs(pair_pool)
    options = {}
    for p in range(5):
        opts = []
        for hand in pairs:
            if prior_play_compatible(base, hand, history, p):
                action = base(hand, target, history, p, Random(0))
                opts.append((hand, action))
        if not opts:
            raise AssertionError(("incompatible observed transcript", p))
        options[p] = opts

    # In five-player mode everyone has exactly two cards at this point.
    # A multivariate hypergeometric weight counts distinct physical-copy
    # allocations, including repeated-number pairs.
    aggregates = defaultdict(lambda: [0, 0, 0, 0, 0])
    hands = [None] * 5
    baseline = [None] * 5

    def enumerate_world(p, left, weight):
        if p == 5:
            if any(left):
                return
            h0, h1 = hands[chosen[0]], hands[chosen[1]]
            values = [baseline[i] for i in range(5)]
            key = (h0, h1)
            slot = aggregates[key]
            slot[0] += weight
            for i, a in enumerate(h0):
                values[chosen[0]] = a
                for j, b in enumerate(h1):
                    values[chosen[1]] = b
                    reveals = [0] * 10
                    for value in values:
                        reveals[value - 1] += 1
                    slot[1 + i * 2 + j] += weight * int(
                        win_from_fourth(target, tuple(reveals), residual))
            return
        for hand, action in options[p]:
            a, b = hand
            x, y = a - 1, b - 1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            ways = (comb(left[x], 2) if x == y else left[x] * left[y])
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            hands[p], baseline[p] = hand, action
            enumerate_world(p + 1, tuple(nxt), weight * ways)

    enumerate_world(0, residual, 1)
    worlds = [(h0, h1, data[0], tuple(data[1:]))
              for (h0, h1), data in aggregates.items()]
    norm = sum(world[2] for world in worlds)
    if not 0 < norm <= 113400:
        raise AssertionError(("bad public posterior", norm))
    return chosen, worlds, norm


@lru_cache(maxsize=2048)
def public_team_plan(history, mode="target"):
    """Two public contingent maps and exact posterior score diagnostics."""
    seats, worlds, norm = public_worlds(history, mode)
    if not worlds:
        return seats, {}, (0, 0, 0, 0)
    base = five_champion()
    target = history[-1][2]
    handtypes = {i: sorted({w[i] for w in worlds}) for i in (0, 1)}
    mapping = {
        i: {h: h.index(base(h, target, history, seats[i], Random(0)))
            for h in handtypes[i]} for i in (0, 1)
    }
    by_hand = {i: defaultdict(list) for i in (0, 1)}
    for h0, h1, wt, payoffs in worlds:
        by_hand[0][h0].append((h0, h1, payoffs))
        by_hand[1][h1].append((h0, h1, payoffs))

    def score():
        return sum(pays[2 * mapping[0][a] + mapping[1][b]]
                   for a, b, weight, pays in worlds)

    initial = score()
    changes = 0
    for _ in range(20):
        changed = False
        for i in (0, 1):
            for hand in handtypes[i]:
                if hand[0] == hand[1]:
                    continue
                points = [0, 0]
                for a, b, pay in by_hand[i][hand]:
                    other = mapping[1-i][b if i == 0 else a]
                    points[0] += pay[other if i == 0 else 2 * other]
                    points[1] += pay[2 + other if i == 0 else 2 * other + 1]
                current = mapping[i][hand]
                decision = int(points[1] > points[0])
                if points[decision] > points[current]:
                    mapping[i][hand] = decision
                    changed = True
                    changes += 1
        if not changed:
            break

    final = score()
    if final < initial:
        raise AssertionError(("posterior expected utility decreased",initial,final))
    selected = {seats[i]: {h: h[index] for h, index in mapping[i].items()}
                for i in (0, 1)}
    return seats, selected, (initial, final, norm, changes)


@dataclass(frozen=True)
class JointFive:
    base: object
    mode: str = "target"

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 4 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if player not in designated_seats(target, self.mode):
            return old
        # Impossible public states require no expensive inference.
        played = Counter(v for _, moves, _ in history for _, v in moves)
        if any(played[v] == 3 for v in range(target, 11)):
            return old
        _, mapping, _ = public_team_plan(history, self.mode)
        return mapping[player].get(tuple(sorted(hand)), old)


def compare(start, count, policies):
    from bayesian_endgame import paired
    out = {name:bytearray(count) for name in policies}
    for k in range(count):
        seed = start + k
        hands = deal(5, Random(seed))
        for name, policy in policies.items():
            out[name][k] = play(hands, policy, Random(seed+10000000))
    print("COHORT",start,count,{name:sum(x) for name,x in out.items()},flush=True)
    for name in out:
        if name != "old":
            print("PAIRED",name,paired(out[name],out["old"]),flush=True)
    return out


def run():
    from five_exact import FiveExact
    base = five_champion()
    policies = {"old": FiveExact(base, "target"),
                "joint_target": JointFive(base, "target"),
                "joint_fixed": JointFive(base, "fixed")}
    # Training seed range is distinct from all earlier published cohorts.
    # Freeze both strategies before confirmation.
    compare(94100000, 180, policies)
    for cohort in (94200000, 94300000):
        compare(cohort, 1200, policies)


if __name__ == "__main__":
    run()
