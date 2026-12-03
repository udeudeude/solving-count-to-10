"""Private-target plurality transfer to STANDARD five- and six-player games.

A deliberately counterintuitive, *non-certified* target override: a player
holding two surviving copies of the public target may play it despite
another player's nominal ownership. A third copy can still collide.
Policies see ONLY own hand, player label, current target and past public
attributable plays. All rounds reveal exactly one card per active player.

This is a controlled test against SIMPLE, HUMAN-EXECUTABLE baselines, NOT
against the substantially stronger computational champions. Do not use
these rules inside an exact posterior strategist without rebuilding that
strategist's prior-action likelihoods for the changed opening.

Frozen exploratory screening (see RESEARCH_LOG.md):
 five: 80600000..80601999, six: 80500000..80503999
Untouched paired validation:
 five: 80700000..80709999, 80800000..80809999
 six: 80900000..80909999, 81000000..81009999
"""
from dataclasses import dataclass
from collections import Counter
from math import sqrt
from random import Random
from game import deal, play
from five_exact import five_champion
from multiplayer_results import NUMBER_OF_PLAYERS, coordinated
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class PrivatePlurality:
    base: object
    earliest_round: int = 1
    min_target: int = 1
    min_copies: int = 2
    eligibility: str = "all"  # all, nonowner, owner

    def __call__(self, hand, target, history, player, rng):
        if self.eligibility not in ("all", "nonowner", "owner"):
            raise ValueError(self.eligibility)
        owner = (target - 1 + len(history)) % (
            5 if hasattr(self.base, "players") else NUMBER_OF_PLAYERS[0])
        allowed = (self.eligibility == "all" or
                   (self.eligibility == "owner" and player == owner) or
                   (self.eligibility == "nonowner" and player != owner))
        if (allowed and len(history) >= self.earliest_round
                and target >= self.min_target
                and hand.count(target) >= self.min_copies):
            # A third surviving copy may be held by another player.
            return target
        return self.base(hand, target, history, player, rng)


def simple_base(players):
    if players == 5:
        return five_champion()
    if players == 6:
        NUMBER_OF_PLAYERS[0] = 6
        return coordinated(horizon=3, certificate_first=True)
    raise ValueError("research limited to STANDARD five/six")


def frozen_challenger(players):
    base = simple_base(players)
    return PrivatePlurality(base, earliest_round=1,
                            min_target=1 if players == 5 else 6)


def paired(new, old):
    if len(new) != len(old) or len(new) < 2:
        raise ValueError("paired samples must be equal and nontrivial")
    rescue = sum(a and not b for a, b in zip(new, old))
    regress = sum(b and not a for a, b in zip(new, old))
    n = len(new)
    difference = (rescue - regress) / n
    variance = (((rescue + regress) / n - difference ** 2)
                * n / (n - 1))
    half = 1.96 * sqrt(max(0, variance) / n)
    return rescue, regress, 100 * difference, 100 * half


def cohort(players, start, count, audit=0):
    base = simple_base(players)
    candidate = frozen_challenger(players)
    result = {"simple": bytearray(count), "plurality": bytearray(count)}
    for i in range(count):
        hands = deal(players, Random(start + i))
        for name, policy in (("simple", base), ("plurality", candidate)):
            if i < audit:
                won, history = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == won
            else:
                won = play(hands, policy, cards_per_turn=1)
            result[name][i] = won
    return result


# Counts include old wins, new wins, rescues, regressions in order.
# Recorded by an independently implemented simulator BEFORE writing this
# repo-level reproducer; actual engine should reproduce them identically.
FROZEN = {
    (5, 80700000): (3094, 3091, 444, 447),
    (5, 80800000): (3028, 3042, 438, 424),
    (6, 80900000): (1229, 1243, 49, 35),
    (6, 81000000): (1180, 1198, 47, 29),
}


def screen(players, start, size):
    """Reproduce the complete 72-variant exploratory screen; NOT a holdout.

    The normal simple control is also included. Equivalent candidates are
    intentionally retained to expose how much purported 'search breadth'
    is superficial repetition.
    """
    base = simple_base(players)
    policies = {"simple": base}
    for r in range(1, 5):
        for copies in (2, 3):
            for eligibility in ("all", "nonowner", "owner"):
                for min_target in (1, 6, 8):
                    key = f"r{r}_copies{copies}_{eligibility}_target{min_target}"
                    policies[key] = PrivatePlurality(
                        base, earliest_round=r, min_target=min_target,
                        min_copies=copies, eligibility=eligibility)
    assert len(policies) == 73
    results = {name: bytearray(size) for name in policies}
    for i in range(size):
        hands = deal(players, Random(start + i))
        for name, policy in policies.items():
            results[name][i] = play(hands, policy, cards_per_turn=1)
    print("SCREEN", players, start, size, "candidates", len(policies) - 1,
          "simple", sum(results["simple"]), flush=True)
    for name in sorted(policies, key=lambda k: -sum(results[k]))[:10]:
        print(" ", name, sum(results[name]),
              paired(results[name], results["simple"]), flush=True)


def run(full=False):
    if not full:
        for n in (5, 6):
            start = 80700000 if n == 5 else 80900000
            result = cohort(n, start, 120, audit=30)
            print("SMOKE", n, start, 120,
                  {k: sum(v) for k, v in result.items()},
                  paired(result["plurality"], result["simple"]), flush=True)
        return

    for n, seeds in ((5, (80700000, 80800000)),
                     (6, (80900000, 81000000))):
        joined_old = bytearray()
        joined_new = bytearray()
        for start in seeds:
            result = cohort(n, start, 10000, audit=50)
            old, new = result["simple"], result["plurality"]
            rescue, regress, delta, half = paired(new, old)
            assert (sum(old), sum(new), rescue, regress) == FROZEN[n, start], (
                n, start, sum(old), sum(new), rescue, regress)
            first_regression = next((start + i for i, (a, b) in
                                     enumerate(zip(new, old)) if b and not a),
                                    None)
            print("FROZEN", n, start, "simple", sum(old),
                  "plurality", sum(new), "rescued", rescue,
                  "regressed", regress, "difference_pp", delta,
                  "95_half_pp", half, "regression_seed", first_regression,
                  flush=True)
            joined_old.extend(old)
            joined_new.extend(new)
        print("COMBINED", n, "simple", sum(joined_old),
              "plurality", sum(joined_new),
              "paired", paired(joined_new, joined_old), flush=True)


if __name__ == "__main__":
    import sys
    if "--screen" in sys.argv:
        screen(5, 80600000, 2000)
        screen(6, 80500000, 4000)
    else:
        run(full="--full" in sys.argv)
