"""Exact, non-Monte-Carlo six-player penultimate decision.

At the start of round four, a designated player computes an exact conditional
distribution over opponents' *possible* remaining hands, given public
attributable choices and the preagreed deterministic champion. For each of
the player's two legal cards, calculate the *exact posterior probability* of
winning the final two rounds, assuming the other five follow that champion.
Unlike exact_belief.py, no random future worlds are drawn for the decision.

This is a computational policy using only legal private/public information.
It is NOT a claim of omniscience or globally optimal coordination.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from bayesian_endgame import champion, cohort, paired, report
from exact_belief import ExactPublicPosterior


def advance_counts(target, counts):
    """Independent count-forward implementation from a number-of-plays vector."""
    while target <= 10 and counts[target - 1] == 1:
        target += 1
    return target


def win_from_fourth(target, fourth, surviving):
    """Evaluate two mandatory reveals by card-conservation alone."""
    after_four = advance_counts(target, fourth)
    if after_four > 10:
        return True
    last = tuple(surviving[i] - fourth[i] for i in range(10))
    return advance_counts(after_four, last) > 10


def exact_action_scores(base, hand, target, history, player):
    """Return (weighted wins if playing hand[0], weighted wins if hand[1], total).

    Dynamic programming enumerates compatible *hypothetical* two-card hands,
    not real hidden cards. Physical-card multiplicity is included exactly.
    The sole designated specialist is the only player allowed to deviate.
    """
    if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
        raise ValueError("two distinct final-two-round choices required")
    posterior = ExactPublicPosterior(base, hand, history, player)
    remain = tuple(3 - Counter(v for _, moves, _ in history
                               for _, v in moves)[k] for k in range(1, 11))
    empty = (0,) * 10
    actions = tuple(hand)
    options = []
    for i, other in enumerate(posterior.others):
        offered = []
        for v, w in posterior.options[i]:
            move = base((v, w), target, history, other, Random(0))
            assert move in (v, w), ("illegal opponent forecast", other, v, w, move)
            offered.append((v - 1, w - 1, move - 1))
        options.append(tuple(offered))

    @lru_cache(maxsize=None)
    def visit(i, left, fourth):
        if i == 5:
            if any(left):
                return (0, 0, 0)
            scores = []
            for action in actions:
                fourth_all = list(fourth)
                fourth_all[action - 1] += 1
                scores.append(int(win_from_fourth(target, tuple(fourth_all), remain)))
            return scores[0], scores[1], 1
        wins_a = wins_b = total = 0
        for v, w, chosen in options[i]:
            if left[v] < (2 if v == w else 1) or left[w] < 1:
                continue
            weight = comb(left[v], 2) if v == w else left[v] * left[w]
            updated = list(left)
            updated[v] -= 1
            updated[w] -= 1
            next_fourth = list(fourth)
            next_fourth[chosen] += 1
            a, b, n = visit(i + 1, tuple(updated), tuple(next_fourth))
            wins_a += weight * a
            wins_b += weight * b
            total += weight * n
        return wins_a, wins_b, total

    a, b, total = visit(0, posterior.counts, empty)
    if total != posterior.total:
        raise AssertionError(("posterior normalization mismatch", total,
                              posterior.total))
    return a, b, total


@dataclass(frozen=True)
class ExactExpectationDecision:
    base: object
    seat_mode: str = "target"  # target, zero
    min_gain: float = 0.0     # absolute required posterior win probability

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if self.seat_mode == "target" and player != (target-1)%6:
            return old
        if self.seat_mode == "zero" and player != 0:
            return old
        a, b, n = exact_action_scores(self.base, hand, target, history, player)
        if hand[0] == old:
            return hand[1] if b - a > n * self.min_gain else old
        return hand[0] if a - b > n * self.min_gain else old


def research():
    base = champion()
    from exact_belief import ExactBeliefDecision
    policies = {
        "old": base,
        "sample16": ExactBeliefDecision(base, "target", 16, "win"),
        "exact": ExactExpectationDecision(base, "target"),
        "exact_005": ExactExpectationDecision(base, "target", 0.05),
        "exact_015": ExactExpectationDecision(base, "target", 0.15),
    }
    # Only TRAINING seeds select the preferred margin, then freeze it.
    train = cohort(80100000, 350, policies, audit=12)
    report("TRAIN_EXACT_EXPECTATION", 80100000, train)
    ranked = sorted(("exact", "exact_005", "exact_015"),
                    key=lambda k: (-sum(train[k]), k))
    frozen = {"old":base, "sample16":policies["sample16"],
              ranked[0]: policies[ranked[0]]}
    print("FROZEN", ranked[0], flush=True)
    validation = cohort(80200000, 2000, frozen, audit=50)
    report("UNTOUCHED_EXACT_EXPECTATION", 80200000, validation)
    skeptical = cohort(80300000, 2000, frozen, audit=50)
    report("SKEPTICAL_EXACT_EXPECTATION", 80300000, skeptical)
    for name in frozen:
        if name == "old":
            continue
        joined = validation[name] + skeptical[name]
        old = validation["old"] + skeptical["old"]
        sample = validation["sample16"] + skeptical["sample16"]
        print("COMBINED", name, "wins", sum(joined), "baseline", sum(old),
              "paired_baseline", paired(joined, old), "paired_sample16",
              paired(joined, sample), flush=True)
        if name not in ("old", "sample16"):
            for start, cohort_data in ((80200000, validation),
                                       (80300000, skeptical)):
                bad = next((start+i for i,(a,b) in enumerate(zip(cohort_data[name],
                                      cohort_data["sample16"])) if not a and b),None)
                print("REGRESSION_VS_SAMPLE16", start, bad, flush=True)
    print("COMPLETE EXACT EXPECTATION", flush=True)


if __name__ == "__main__":
    research()
