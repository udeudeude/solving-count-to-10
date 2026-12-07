"""H208: public collateral classifier mixed with numeric rank-resource signal.

Unorthodox hypothesis: which rank a claimant spent may matter to the cards
left for finishing, even when a learned label predicts rank-one ownership.
All scoring is frozen before dealing; private inputs are own hand only.
This source tests exploratory actual victories, NOT a promoted champion.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random
import argparse

from game import deal, play
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from h203_passive_collateral_standard import (
    H203PassiveCollateral, outside, predeal_model,
)
from h205_coherent_passive_six import H205CoherentPassiveSix
from standard_champions import champion_standard

SEEDS = (1248600000, 1249600000)
COUNT = 400
AUDIT = 10
MODES = ("favor_high", "favor_low")
REFERENCE_IDS = {"favor_high": "h208_favor_high",
                 "favor_low": "h208_favor_low"}
SLOPE = {"favor_high": 0.35, "favor_low": -0.35}


@lru_cache(maxsize=2)
def fused_model(mode):
    if mode not in MODES:
        raise ValueError("frozen H208 fusion modes only")
    learned = predeal_model(6)
    return {(seat, value): learned[(seat, value)] +
            SLOPE[mode] * (value - 6)
            for seat in outside(6) for value in range(2, 11)}


@lru_cache(maxsize=2)
def opening(mode):
    return H203PassiveCollateral(6, fused_model(mode))


@dataclass(frozen=True)
class H208FusedCollateralSix:
    mode: str = "favor_high"
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.mode not in MODES or self.cap != 10000 or self.passes != 2:
            raise ValueError("H208 parameters frozen before developmental comparison")

    def __call__(self, hand, target, history, seat, rng):
        reference = opening(self.mode)
        ordinary = reference(hand, target, history, seat, rng)
        if len(history) != 3 or len(hand) != 2:
            return ordinary
        tables, mass, _info = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "best",
            REFERENCE_IDS[self.mode], "initial", "portfolio")
        if not tables:
            return ordinary
        pair = tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("H208 wrong altered-policy posterior", self.mode, seat, pair))
        choice = tables[seat][pair]
        if choice not in hand:
            raise AssertionError("H208 chose unavailable physical card")
        return choice


def exact_paired_p(rescues, regressions):
    # Exact integer binomial test, no third-party package or normal approximation.
    from h207_six_confirmation import exact_paired_p as original
    return original(rescues, regressions)


def cohort(start, count=COUNT, audit=AUDIT):
    if start not in SEEDS or count < 2 or not 0 <= audit <= count:
        raise ValueError("H208 frozen disjoint developmental seed and audit")
    policies = {
        "champion": champion_standard(6),
        "trained": H205CoherentPassiveSix("trained"),
        "favor_high": H208FusedCollateralSix("favor_high"),
        "favor_low": H208FusedCollateralSix("favor_low"),
    }
    results = {name: bytearray(count) for name in policies}
    diagnostics = Counter()
    witness = {}
    for i in range(count):
        seed = start+i
        physical = deal(6,Random(seed))
        assert tuple(map(len,physical)) == (5,)*6
        traces = {}
        for name, policy in policies.items():
            won,history = play(physical,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
            results[name][i] = int(won)
            traces[name] = history
            if i < audit or i%137 == 0:
                assert (independent_replay(physical,history)>10) == won
                assert all(tuple(s for s,_v in moves) == tuple(range(6))
                           for _t,moves,_after in history)
                if name in MODES and len(history)>=3:
                    for seat,hand in enumerate(physical):
                        # Audited true private residual pair explains whole opening.
                        used = [v for _b,m,_a in history[:3]
                                for p,v in m if p == seat]
                        residual = list(hand)
                        for v in used:
                            residual.remove(v)
                        assert prior_play_compatible(
                            opening(name),tuple(sorted(residual)),history[:3],seat)
        for mode in MODES:
            diagnostics[(mode,"opening_changed_vs_trained")] += (
                traces[mode][:3]!=traces["trained"][:3])
            diagnostics[(mode,"opening_changed_vs_champion")] += (
                traces[mode][:3]!=traces["champion"][:3])
            if results[mode][i] and not results["champion"][i]:
                witness.setdefault((mode,"rescued"),seed)
            if results["champion"][i] and not results[mode][i]:
                witness.setdefault((mode,"regressed"),seed)
        if (i+1)%100 == 0:
            print("H208_PROGRESS",start,i+1,
                  {name:sum(bits[:i+1]) for name,bits in results.items()},
                  flush=True)
    print("H208_COMPLETE",start,count,"wins",
          {name:sum(bits) for name,bits in results.items()},
          "diagnostics",{str(k):v for k,v in diagnostics.items()},
          "witnesses",{str(k):v for k,v in witness.items()},flush=True)
    for mode in MODES:
        for control in ("champion","trained"):
            r = sum(a and not b for a,b in zip(results[mode],results[control]))
            l = sum(b and not a for a,b in zip(results[mode],results[control]))
            print("H208_PAIRED",start,mode,"vs",control,
                  "rescues",r,"regressions",l,
                  "delta_pp",100*(r-l)/count,
                  "exact_p",exact_paired_p(r,l),flush=True)
    return results


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("start",type=int,choices=SEEDS)
    ap.add_argument("--count",type=int,default=COUNT)
    ap.add_argument("--audit",type=int,default=AUDIT)
    a = ap.parse_args()
    cohort(a.start,a.count,a.audit)
