"""Publicly nominated SIX STANDARD fifth specialist: an anti-information experiment.

Prior work tested the numerically lower/higher spare seat separately. Here the
team chooses between those two seats FROM THE PUBLIC THREE-ROUND TRANSCRIPT,
not the private hands. The hypothesis is that previously collision-heavy
spares preserve valuable later cards and deserve extra exact computation.
Its inverse is a prespecified falsification control.

The nominated seat alone uses the existing correctly shield-conditioned exact
physical posterior. All other seats keep the frozen advanced reference.
The entire nomination and response rule is agreed BEFORE any deal. Every seat
plays one card simultaneously. No actual opponent hand is consulted.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from conditioned_spare_six import ConditionedSpareSix, spare_seats
from game import deal, play
from policy_conditioned_posterior import (
    PolicyConditionedPosterior, actual_shield)
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

MODES = ("high", "low", "parity", "frontier5", "frontier7",
         "collision_max", "collision_min", "singleton_max")


def public_role(history, mode):
    """Return low/high using only public, attributable information."""
    if mode not in MODES:
        raise ValueError("unknown publicly precommitted nomination")
    if len(history) != 3:
        raise ValueError("nomination requires three completed SIX rounds")
    low, high = spare_seats(tuple(history))
    target = history[-1][2]
    if mode in ("low", "high"):
        return mode
    if mode == "parity":
        return "high" if target % 2 == 0 else "low"
    if mode == "frontier5":
        return "high" if target >= 5 else "low"
    if mode == "frontier7":
        return "high" if target >= 7 else "low"
    collisions = Counter()
    singletons = Counter()
    for _before, moves, _after in history:
        freq = Counter(v for _p, v in moves)
        for p, v in moves:
            collisions[p] += freq[v] >= 2
            singletons[p] += freq[v] == 1
    if mode == "collision_max":
        return "low" if collisions[low] > collisions[high] else "high"
    if mode == "collision_min":
        return "low" if collisions[low] < collisions[high] else "high"
    if mode == "singleton_max":
        return "low" if singletons[low] > singletons[high] else "high"
    raise AssertionError("unreachable public role")


@dataclass(frozen=True)
class DynamicSpareSix:
    reference: object
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("unrecognized mode")

    def __call__(self, hand, target, history, player, rng):
        if len(history) != 3 or len(hand) != 2:
            return self.reference(hand, target, history, player, rng)
        role = public_role(tuple(history), self.mode)
        return ConditionedSpareSix(self.reference, role)(
            hand, target, history, player, rng)


def cohort(start, count, audit=18):
    if count < 2:
        raise ValueError("paired sample required")
    base = actual_shield(6)
    policies = {"shield":base}
    policies.update((m, DynamicSpareSix(base,m)) for m in MODES)
    wins = {name:bytearray(count) for name in policies}
    nominations = Counter()
    by_target = Counter()
    changes = Counter()
    first = {}
    for i in range(count):
        seed = start+i
        initial = deal(6, Random(seed))
        traces = {}
        for name, policy in policies.items():
            won, trace = play(initial,policy,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
            wins[name][i] = won
            traces[name] = trace
            if i < audit:
                assert (independent_replay(initial,trace)>10) == bool(won), (
                    "independent counting replay",name,seed)
                assert all(tuple(p for p,_ in moves) == tuple(range(6))
                           for _,moves,_ in trace), (name,seed)
        prior = traces["shield"]
        prefix = prior[:3]
        if len(prior) <= 3:
            continue
        target = prefix[-1][2]
        assert all(traces[name][:3] == prefix for name in policies), (
            "dynamic nomination changed opening",seed)
        for name in MODES:
            role = public_role(prefix,name)
            nominations[(name,role)] += 1
            by_target[(name,target,role)] += 1
            changes[name] += traces[name] != prior
            if wins[name][i] and not wins["high"][i]:
                first.setdefault((name,"rescue_vs_high"),seed)
            if wins["high"][i] and not wins[name][i]:
                first.setdefault((name,"regression_vs_high"),seed)
        if i < audit:
            residual=[list(h) for h in initial]
            for _,moves,_ in prefix:
                for p,v in moves:
                    residual[p].remove(v)
            for name in MODES:
                selected=spare_seats(prefix)[int(public_role(prefix,name)=="high")]
                posterior=PolicyConditionedPosterior(
                    6,base,residual[selected],prefix,selected)
                assert posterior.supports(residual),(
                    "physical world excluded by selected posterior",seed,name)
                assert posterior.total > 0
    print("DYNAMIC_SPARE_SIX",start,count,
          "wins",{k:sum(v) for k,v in wins.items()},
          "nominations",{str(k):v for k,v in sorted(nominations.items())},
          "changes",dict(changes),
          "first", {str(k):v for k,v in first.items()},flush=True)
    print("DYNAMIC_SPARE_TARGETS",start,count,
          {str(k):v for k,v in sorted(by_target.items())},flush=True)
    for name in MODES:
        for ref in ("high","shield"):
            r,l,d,h=paired(wins[name],wins[ref])
            print("DYNAMIC_SPARE_PAIRED",start,count,name,"versus",ref,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return wins


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=18)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)
