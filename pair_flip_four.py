"""Escaping two-seat Bayesian team local minima by joint contingency flips.

The existing four-player JointFour public policy is locally optimal in the
sense that changing any SINGLE private-hand contingent action cannot improve
the expected team result. Yet two changes (one per seat) can improve jointly.
Search all such paired flips, take the best strictly beneficial one, and
reoptimize each single-hand contingency until stable. Iterate. The score is
exact over physically weighted worlds consistent with PUBLIC prior rounds.

No actual hidden opponent hands or post-deal messages are used. This
improves conditional expected payoff, NOT every individual realized deal.
The enhanced team plan need not be the global Bayesian-team optimum.
"""
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from game import deal, play
from free_absence import FreeAbsence
from joint_bayes_four import JointFour, plan_worlds, public_plan


@lru_cache(maxsize=4096)
def pair_plan(history):
    worlds = plan_worlds(history)
    published = public_plan(history)[0]
    handtypes = {p: tuple(sorted(published[p])) for p in (0, 1)}
    mapping = {p: {h: h.index(published[p][h]) for h in handtypes[p]}
               for p in (0, 1)}
    byhand = {p: defaultdict(list) for p in (0, 1)}
    for h0, h1, wt, pay in worlds:
        byhand[0][h0].append((h0, h1, wt, pay))
        byhand[1][h1].append((h0, h1, wt, pay))

    def score():
        return sum(wt * pay[2*mapping[0][h0]+mapping[1][h1]]
                   for h0, h1, wt, pay in worlds)

    initial = score()

    def relax():
        for _ in range(20):
            changed = False
            for seat in (0, 1):
                for hand in handtypes[seat]:
                    if hand[0] == hand[1]:
                        continue
                    scores = [0, 0]
                    for h0, h1, wt, pay in byhand[seat][hand]:
                        other = mapping[1-seat][h1 if seat == 0 else h0]
                        scores[0] += wt * pay[other if seat == 0 else 2*other]
                        scores[1] += wt * pay[2+other if seat == 0 else 2*other+1]
                    if scores[0] == scores[1]:
                        continue
                    desired = 0 if scores[0] > scores[1] else 1
                    if mapping[seat][hand] != desired:
                        mapping[seat][hand] = desired
                        changed = True
            if not changed:
                break

    escapes = 0
    for _ in range(12):
        current = score()
        best_gain = 0
        best = None
        for h0 in handtypes[0]:
            if h0[0] == h0[1]:
                continue
            mapping[0][h0] = 1 - mapping[0][h0]
            for h1 in handtypes[1]:
                if h1[0] == h1[1]:
                    continue
                mapping[1][h1] = 1 - mapping[1][h1]
                gain = score() - current
                if gain > best_gain:
                    best_gain, best = gain, (h0, h1)
                mapping[1][h1] = 1 - mapping[1][h1]
            mapping[0][h0] = 1 - mapping[0][h0]
        if best is None:
            break
        h0, h1 = best
        mapping[0][h0] = 1 - mapping[0][h0]
        mapping[1][h1] = 1 - mapping[1][h1]
        escapes += 1
        relax()

    final = score()
    assert final >= initial
    return ({p: {h: h[idx] for h, idx in mapping[p].items()}
             for p in (0, 1)}, (initial, final, escapes))


@dataclass(frozen=True)
class PairFour:
    base: object

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 6 or player not in (0, 1) or len(hand) != 2 or hand[0] == hand[1]:
            return old
        return pair_plan(history)[0][player].get(tuple(sorted(hand)), old)


def cohort(start, n):
    base = FreeAbsence(4, 1, "all")
    baseline = JointFour(base)
    candidate = PairFour(base)
    wins = [0, 0]
    rescued = regressed = 0
    for seed in range(start, start+n):
        hands = deal(4, Random(seed))
        a = play(hands, baseline)
        b = play(hands, candidate)
        wins[0] += a
        wins[1] += b
        rescued += int(b and not a)
        regressed += int(a and not b)
    print("PAIR_ESCAPE_COHORT", start, n, wins,
          "rescued", rescued, "regressed", regressed, flush=True)
    return wins, rescued, regressed


if __name__ == "__main__":
    for start in (92600000, 92700000):
        cohort(start, 10000)
