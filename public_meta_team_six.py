"""Exact PUBLIC selector over competing lawful six-player Bayesian role plans.

Research hypothesis: selecting the specialist NOMINATION by its exact expected
conditional team payoff is better than selecting it by a fixed public
productivity proxy, while retaining all three pre-deal BookSix rounds.

Every candidate team plan is computed from the *same* publicly attributable
history, the same BookSix-conditioned physical posterior, and all
hypothetical (not real) opponent pairs. The three selected seats use only
their own pair to consult the common public contingency map. Every active
seat still plays exactly one card. This is an expensive computer-assisted
protocol, not a claim about human mental arithmetic.

For every compatible public opening H, max_m E[win | H, plan_m] is at least
the expected success of the fixed JointThreeSix and ThirdSix plans, since
the fixed mode is included and JointThreeSix's model-expected payoff is
noninferior to ThirdSix's. The theorem is conditional on the model and
opening; it does NOT ensure pointwise game superiority or global optimality.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import sqrt
from random import Random
import sys

from dynamic_role_team_six import DynamicRoleSix, paired
from evolved_codebook import BookSix
from game import deal, play
from joint_three_six import JointThreeSix, public_three_plan
from third_six import ThirdSix
from final_round_reservation import independent_replay

# Chosen before looking at any outcome of the meta-policy experiment.
MODES = ("fixed", "productive", "reverse", "collided")


@lru_cache(maxsize=256)
def best_public_nomination(history, modes=MODES, base=None):
    """Return (mode, seats, public contingent action map, diagnostics).

    Diagnostics = (selected weighted payoff, physical posterior mass,
    fixed-plan payoff, incumbent ThirdSix payoff, mode->weighted payoff).
    All option scores use the identical physical-world posterior. Selection
    is fully public, deterministic, and resolved *before* private lookup.
    """
    if len(history) != 3:
        raise ValueError("six players require three attributable public rounds")
    if not modes or modes[0] != "fixed" or len(modes) != len(set(modes)):
        raise ValueError("fixed baseline must be included and listed first")
    if not set(modes).issubset(MODES):
        raise ValueError("unsupported nomination family")
    alternatives = []
    masses = set()
    for mode in modes:
        seats, plan, diag = public_three_plan(history, mode, base)
        initial, third, best, mass, worlds, changes = diag
        if mass:
            if not (best >= third >= initial and worlds > 0):
                raise AssertionError(("invalid exact value", mode, diag))
            masses.add(mass)
        else:
            if best or plan:
                raise AssertionError(("zero-mass policy has actions", mode))
        alternatives.append((mode, seats, plan, best, mass, third))
    if len(masses) > 1:
        raise AssertionError(("distinct posteriors for identical public opening",
                              masses))
    selected = max(alternatives, key=lambda x: x[3])
    fixed = alternatives[0]
    if selected[3] < fixed[3] or fixed[3] < fixed[5]:
        raise AssertionError("public selection lost conditional expected value")
    return (selected[0], selected[1], selected[2],
            (selected[3], selected[4], fixed[3], fixed[5],
             tuple((x[0], x[3]) for x in alternatives)))


@dataclass(frozen=True)
class BestPublicNominationSix:
    modes: tuple = MODES

    def __post_init__(self):
        if not self.modes or self.modes[0] != "fixed":
            raise ValueError("include fixed three-seat champion first")
        if len(set(self.modes)) != len(self.modes):
            raise ValueError("repeated mode")

    def __call__(self, hand, target, history, player, rng):
        base = BookSix()
        old = base(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        _, seats, plan, _ = best_public_nomination(history, self.modes)
        if player not in seats:
            return old
        return plan.get(player, {}).get(tuple(sorted(hand)), old)


def cohort(start, n, audit=20):
    """Paired actual games plus variance-reduced exact public-state values."""
    policies = {
        "incumbent": ThirdSix(),
        "fixed_joint": JointThreeSix(),
        "productive": DynamicRoleSix("productive", 3),
        "reverse": DynamicRoleSix("reverse", 3),
        "collided": DynamicRoleSix("collided", 3),
        "public_meta": BestPublicNominationSix(),
    }
    outcomes = {name: bytearray(n) for name in policies}
    gain_old, gain_fixed = [], []
    nominations = {mode: 0 for mode in MODES}
    positive = 0
    first_nonfixed = None
    for i in range(n):
        seed = start+i
        hands = deal(6, Random(seed))
        public_history = None
        for name, policy in policies.items():
            if name == "incumbent":
                won, history = play(hands, policy, Random(seed+10_000_000),
                                    trace=True, cards_per_turn=1)
                public_history = history
                if i < audit:
                    assert (independent_replay(hands, history)>10) == won
            elif i < audit:
                won, history = play(hands, policy, Random(seed+10_000_000),
                                    trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history)>10) == won
                assert history[:3] == public_history[:3]
            else:
                won = play(hands, policy, Random(seed+10_000_000),
                           cards_per_turn=1)
            outcomes[name][i] = won
        if len(public_history) >= 3 and public_history[2][2] <= 10:
            mode, seats, plan, d = best_public_nomination(public_history[:3])
            new, mass, fixed, third, _ = d
            if mass:
                nominations[mode] += 1
                gain_old.append((new-third)/mass)
                gain_fixed.append((new-fixed)/mass)
                positive += int(new > fixed)
                if mode != "fixed" and first_nonfixed is None:
                    first_nonfixed = (seed,mode,new,fixed,mass,seats)
            else:
                gain_old.append(0.)
                gain_fixed.append(0.)
        else:
            gain_old.append(0.)
            gain_fixed.append(0.)

    incumbent=outcomes["incumbent"]
    for name, result in outcomes.items():
        r,l,d,h=paired(result,incumbent)
        print("PUBLIC_META_ACTUAL",start,n,name,
              "wins",sum(result),"incumbent",sum(incumbent),
              "rescues",r,"regressions",l,
              "difference_pp",round(d,5),"95half_pp",round(h,5),
              "rescue_witness",next((start+i for i,(a,b) in
                    enumerate(zip(result,incumbent)) if a and not b),None),
              "regression_witness",next((start+i for i,(a,b) in
                    enumerate(zip(result,incumbent)) if b and not a),None),
              flush=True)
    for label, values in (("vs_third",gain_old),("vs_fixed_joint",gain_fixed)):
        mean=sum(values)/n
        v=sum((x-mean)**2 for x in values)/(n-1)
        half=1.96*sqrt(v/n)
        print("PUBLIC_META_EXACT",start,n,label,
              "expected_gain_pp",round(100*mean,6),
              "95half_pp",round(100*half,6),
              "positive_over_fixed_histories",positive,
              "nominations",nominations,
              "first_nonfixed",first_nonfixed,flush=True)
    return outcomes


if __name__ == "__main__":
    start = int(sys.argv[1]) if len(sys.argv)>1 else 95000000
    n = int(sys.argv[2]) if len(sys.argv)>2 else 100
    cohort(start,n,audit=min(30,n))
