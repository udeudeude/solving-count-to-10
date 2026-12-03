"""Six-player learned-codebook protocol with sound public absence rerouting.

Pre-agreed ownership is normally BOOK[round][value-1]. An obsolete reveal
proves that revealing player had no then-designated future cards, because
every such card outranks every obsolete card (certificates outrank both but
are never obsolete). No new cards enter anyone's hand. Thus absence is
permanent. Reconstruct each round's assignments from the *prior* public
record to avoid simultaneous-information leakage. Test whether immediately
reassigning those disproved claims improves the learned codebook.

No acting player receives or queries anyone's actual hidden hand.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from math import sqrt
import sys

from evolved_codebook import BOOK, BookSix
from game import deal, play
from final_round_reservation import independent_replay

TRAIN_START = 82600000
TRAIN_N = 4000
HOLDOUTS = (82800000, 82900000)
HOLDOUT_N = 10000
# Freeze only *after* reviewing TRAIN_START; do not tune with holdout results.
FROZEN = None


@dataclass(frozen=True)
class AdaptiveBookSix:
    mode: str = "all"  # none, target, all
    direction: int = 1 # forward or backward search over available seats
    horizon: int = 3

    def __post_init__(self):
        if self.mode not in ("none", "target", "all"):
            raise ValueError("invalid rerouting mode")
        if self.direction not in (-1, 1):
            raise ValueError("direction must be +/-1")

    def owner(self, value, target, round_no, absent):
        base = BOOK[round_no][value-1]
        if self.mode == "none" or (self.mode == "target" and value != target):
            return base
        for i in range(6):
            p = (base + self.direction * i) % 6
            if value not in absent[p]:
                return p
        # An uncounted number cannot truly be absent from every hand;
        # retaining the original owner also makes the function total.
        return base

    def public_absences(self, history):
        absent = [set() for _ in range(6)]
        for r, (target, choices, after) in enumerate(history):
            if not 0 <= r < 5:
                raise ValueError("too many six-player rounds")
            # Snapshot all owners BEFORE any of the simultaneous choices.
            owners = {v: self.owner(v, target, r, absent)
                      for v in range(target, 11)}
            newly = [set() for _ in range(6)]
            for p, played in choices:
                if played < target:
                    newly[p].update(v for v, claimant in owners.items()
                                    if claimant == p)
            for p in range(6):
                absent[p].update(newly[p])
        return absent

    def __call__(self, hand, target, history, player, rng):
        if not hand or not 0 <= player < 6:
            raise ValueError("requires an active six-player seat")
        round_no = len(history)
        if not 0 <= round_no < 5:
            raise ValueError("six-player STANDARD has at most five rounds")
        values = sorted(set(hand))
        discarded = Counter(v for _, choices, _ in history for _, v in choices)
        cert = [v for v in values if target <= v < target+self.horizon
                and hand.count(v)+discarded[v] == 3]
        if cert:
            return cert[0]
        absent = self.public_absences(history)
        owned = lambda v: self.owner(v, target, round_no, absent) == player
        groups = (
            [v for v in values if v >= target and owned(v)],
            [v for v in values if v < target and owned(v)],
            [v for v in values if v < target and not owned(v)],
            [v for v in values if v >= target and not owned(v)],
        )
        return next(v for group in groups for v in group)


VARIANTS = {
    "no_reroute": AdaptiveBookSix("none"),
    "target_forward": AdaptiveBookSix("target", 1),
    "target_backward": AdaptiveBookSix("target", -1),
    "all_forward": AdaptiveBookSix("all", 1),
    "all_backward": AdaptiveBookSix("all", -1),
}


def audit_absences(initial_hands, policy, history):
    """External auditor only: compare public deductions against true hands."""
    live = [list(h) for h in initial_hands]
    target = 1
    for r, (before, moves, after) in enumerate(history):
        assert before == target
        for p, prohibited in enumerate(policy.public_absences(history[:r])):
            assert not prohibited.intersection(live[p]), (
                "unsound absence", r, p, prohibited, live[p])
        assert sorted(p for p, _ in moves) == list(range(6))
        counts = Counter()
        for p, v in moves:
            assert v in live[p]
            live[p].remove(v)
            counts[v] += 1
        while target <= 10 and counts[target] == 1:
            target += 1
        assert after == target
    for p, prohibited in enumerate(policy.public_absences(history)):
        assert not prohibited.intersection(live[p])


def paired(a, b):
    assert len(a) == len(b) > 1
    n = len(a)
    rescue = sum(x and not y for x, y in zip(a, b))
    regress = sum(y and not x for x, y in zip(a, b))
    difference = (rescue-regress)/n
    variance = ((rescue+regress)/n - difference*difference)*n/(n-1)
    return rescue, regress, 100*difference, 196*sqrt(max(variance, 0)/n)


def cohort(start, n, policies, audit=0):
    outcomes = {name: bytearray(n) for name in policies}
    for k in range(n):
        hands = deal(6, Random(start+k))
        for name, policy in policies.items():
            if k < audit:
                win, hist = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, hist) > 10) == win
                if isinstance(policy, AdaptiveBookSix):
                    audit_absences(hands, policy, hist)
            else:
                win = play(hands, policy, cards_per_turn=1)
            outcomes[name][k] = win
    return outcomes


def report(stage, seed, samples):
    base = samples["book"]
    print(stage, "start", seed, "n", len(base), flush=True)
    for name, results in samples.items():
        rescue, regress, diff, half = paired(results, base)
        regression = next((seed+i for i, (a,b) in
                           enumerate(zip(results, base)) if b and not a), None)
        print(name, "wins", sum(results), "book", sum(base),
              "rescue", rescue, "regress", regress,
              "delta_pp", round(diff, 5), "95_half_pp", round(half, 5),
              "regression_seed", regression, flush=True)


def train():
    policies = {"book": BookSix(), **VARIANTS}
    results = cohort(TRAIN_START, TRAIN_N, policies, audit=60)
    assert results["book"] == results["no_reroute"]
    report("TRAIN_ONLY", TRAIN_START, results)
    ranked = sorted((k for k in VARIANTS if k != "no_reroute"),
                    key=lambda k: (-sum(results[k]), k))
    print("TRAIN_RANKING", ranked, "preferred", ranked[0], flush=True)
    print("DO_NOT_USE_HOLDOUTS_UNTIL_POLICY_IS_FROZEN", flush=True)


def holdout(seed):
    if FROZEN not in VARIANTS or FROZEN == "no_reroute":
        raise RuntimeError("freeze one selected candidate from training first")
    from exact_expectation import ExactExpectationDecision
    base, candidate = BookSix(), VARIANTS[FROZEN]
    policies = {
        "book": base,
        "adaptive": candidate,
        "book_exact": ExactExpectationDecision(base, "target"),
        "adaptive_exact": ExactExpectationDecision(candidate, "target"),
    }
    results = cohort(seed, HOLDOUT_N, policies, audit=50)
    report("FROZEN_HOLDOUT", seed, results)
    for name in ("adaptive", "adaptive_exact"):
        against = "book" if name == "adaptive" else "book_exact"
        print("CHAMPION_COMPARISON", name, against,
              paired(results[name], results[against]), flush=True)



def diagnose(n=TRAIN_N):
    """Independent same-prefix action audit on the already-used training deals.

    Quantify whether sound public absence information is ever actionable.
    Inspects real hands ONLY as an external auditor comparing the policies;
    those hands never enter the actors' functions.
    """
    totals = Counter()
    for seed in range(TRAIN_START, TRAIN_START+n):
        hands = deal(6, Random(seed))
        _, history = play(hands, BookSix(), trace=True)
        live = [list(hand) for hand in hands]
        for r, (target, moves, after) in enumerate(history):
            past = history[:r]
            for name, policy in VARIANTS.items():
                absent = policy.public_absences(past)
                totals[name + "_inferred_value_absences"] += sum(
                    len(x) for x in absent)
                totals[name + "_rerouted_claims"] += sum(
                    policy.owner(v, target, r, absent) != BOOK[r][v-1]
                    for v in range(target, 11))
                for p in range(6):
                    ref = BookSix()(tuple(live[p]),target,past,p,Random(0))
                    new = policy(tuple(live[p]),target,past,p,Random(0))
                    totals[name + "_different_local_actions"] += new != ref
            for p, v in moves:
                live[p].remove(v)
    print("BOOK_ABSENCE_DIAGNOSTIC", "seeds", TRAIN_START,
          "n", n, dict(sorted(totals.items())), flush=True)

if __name__ == "__main__":
    if "--diagnose" in sys.argv:
        diagnose()
    elif "--train" in sys.argv:
        train()
    elif "--cohort" in sys.argv:
        seed = int(sys.argv[sys.argv.index("--cohort")+1])
        if seed not in HOLDOUTS:
            raise SystemExit("unregistered holdout seed")
        holdout(seed)
    else:
        print("Run with --train or --cohort 82800000/82900000")
