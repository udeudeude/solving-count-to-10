"""H310: a legal local private codebook mosaic, public-stall repair,
and an EXACTLY RECONDITIONED original-deck SIX terminal posterior.
Research candidate; no champion claim.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h292_dual_opening import H292DualOpening
from standard_champions import champion_standard, pre_h126_six, pre_h191_standard

MODES = ("concentrated", "dispersed")
STARTS = (2508100600, 2509100600)
GAMES = 300
CAP = 10000


def choose_dual(hand, mode):
    if mode not in MODES:
        raise ValueError("unregistered H310 private partition")
    concentrated = hand.count(1) >= 2 or hand.count(2) >= 2
    return concentrated if mode == "concentrated" else not concentrated


def public_stall(history):
    return bool(history) and history[0][0] == history[0][2] == 1


@dataclass(frozen=True)
class H310Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H310 fixed public protocol only")

    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("physical SIX active seat required")
        if not history and choose_dual(hand, self.mode):
            return H292DualOpening(6)(hand, target, history, seat, rng)
        if 1 <= len(history) < 3 and target == 1 and public_stall(history):
            return CountCertificateCharter(6, "count_rotate_certificate")(
                hand, target, history, seat, rng)
        if len(history) < 3:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        return pre_h126_six()(hand, target, history, seat, rng)


@lru_cache(maxsize=160)
def h310_plan(public, mode):
    if mode not in MODES or len(public) != 3:
        raise ValueError("H310 exact SIX three-round cut only")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h310_" + mode, "initial", "portfolio")


@dataclass(frozen=True)
class H310CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H310 fixed mode")

    def __call__(self, hand, target, history, seat, rng):
        baseline = H310Opening(self.mode)
        if len(history) != 3 or len(hand) != 2:
            return baseline(hand, target, history, seat, rng)
        tables, mass, stats = h310_plan(tuple(history), self.mode)
        if not tables:
            return baseline(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("true H310 own pair excluded", seat, own))
        if not 0 <= stats[1] <= stats[2] <= mass:
            raise AssertionError("coherent final plan objective regressed")
        chosen = tables[seat][own]
        if chosen not in hand:
            raise AssertionError("nonphysical H310 final card")
        return chosen


def paired_p(a, b):
    n = a + b
    return (min(1.0, 2 * sum(comb(n, k) for k in range(min(a,b) + 1)) / 2**n)
            if n else 1.0)


def cohort(start, mode, games=GAMES, audit=GAMES):
    if mode not in MODES or start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("H310 SIX registered research blocks only")
    if not 0 <= audit <= games:
        raise ValueError("invalid independent audit count")
    from h307_reconditioned_six import H307ReconditionedSix
    arms = {"H196": champion_standard(6),
            "H307": H307ReconditionedSix(),
            "same_opening_weak": H310Opening(mode),
            "H310": H310CoherentSix(mode)}
    totals = Counter()
    witnesses = {}
    for index in range(games):
        seed = start + index
        hands = deal(6, Random(seed))
        assert tuple(map(len, hands)) == (5,)*6
        assert Counter(v for h in hands for v in h) == Counter(
            {v:3 for v in range(1,11)})
        wins = {}
        histories = {}
        for name, rule in arms.items():
            won, trace = play(hands, rule, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            wins[name] = won
            histories[name] = trace
            totals[name + "_wins"] += int(won)
            if index < audit:
                assert (independent_replay(hands, trace) > 10) == won
                for _,moves,_ in trace:
                    assert tuple(s for s,_ in moves) == tuple(range(6))
        assert histories["H310"][:3] == histories["same_opening_weak"][:3]
        totals["first_changed_from_H196"] += int(
            histories["H310"][0] != histories["H196"][0])
        totals["opening_changed_from_H196"] += int(
            histories["H310"][:3] != histories["H196"][:3])
        totals["public_first_stalled"] += int(public_stall(histories["H310"]))
        if len(histories["H310"]) > 3:
            tables,mass,stats = h310_plan(histories["H310"][:3],mode)
            totals["eligible_plan"] += int(bool(tables))
            totals["complexity_capped"] += int(not tables and stats[0] > CAP)
            if tables:
                assert 0 <= stats[1] <= stats[2] <= mass
                totals["strict_expected_gain"] += int(stats[2] > stats[1])
                if index < audit:
                    remaining=[list(h) for h in hands]
                    for _,moves,_ in histories["H310"][:3]:
                        for seat,value in moves:
                            remaining[seat].remove(value)
                    for seat,hand in enumerate(remaining):
                        assert tuple(sorted(hand)) in tables[seat]
        for base in ("H196","H307","same_opening_weak"):
            if wins["H310"] and not wins[base]:
                totals["rescue_vs_"+base] += 1
                witnesses.setdefault("rescue_vs_"+base,seed)
            if wins[base] and not wins["H310"]:
                totals["regression_vs_"+base] += 1
                witnesses.setdefault("regression_vs_"+base,seed)
        if (index+1)%50==0:
            print("H310_PROGRESS",mode,start,index+1,flush=True)
    output={"players":6,"mode":mode,"start":start,"games":games,
            "counts":dict(sorted(totals.items())),
            "paired_exact_p":{b:paired_p(totals["rescue_vs_"+b],
                                         totals["regression_vs_"+b])
                              for b in ("H196","H307","same_opening_weak")},
            "witness_seeds":witnesses,
            "private_hand_only":True,"public_branch":True,
            "initial_physical_deck_posterior":True,
            "virgin_championship_holdouts_used":False}
    print("H310_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=MODES)
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.mode,a.games,a.audit)
