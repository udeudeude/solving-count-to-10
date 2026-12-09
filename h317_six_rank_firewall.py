"""H317: SIX privately executable rank-one collision firewall and reconditioned posterior.

All actions read only the player's own hand, public attributable history,
predeal nominated seats, and a local pseudorandom source. No forbidden
opponent card information enters a playable action.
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
from standard_champions import (
    champion_standard, pre_h126_six, pre_h191_standard,
)

MODES = ("duplicate_cyclic", "low")
STARTS = (2917170600, 2918170600)
GAMES = 300
CAP = 10000
NOMINATED = (0, 3)


@dataclass(frozen=True)
class H317Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H317 predealt public charter must be frozen")

    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("SIX active seat and physical private hand required")
        if not history:
            if target != 1:
                raise AssertionError("initial target must be 1")
            from h316_protected_rank_charters import charter_action
            return charter_action(hand, seat, 6, self.mode)
        if len(history) < 3:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        return pre_h126_six()(hand, target, history, seat, rng)


@lru_cache(maxsize=200)
def h317_plan(public, mode):
    if len(public) != 3 or mode not in MODES:
        raise ValueError("H317 original SIX third-round public cutoff")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h317_" + mode, "initial", "portfolio")


@dataclass(frozen=True)
class H317CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("Fixed H317 low/high mode")

    def __call__(self, hand, target, history, seat, rng):
        opening = H317Opening(self.mode)
        if len(history) != 3 or len(hand) != 2:
            return opening(hand, target, history, seat, rng)
        tables, mass, stats = h317_plan(tuple(history), self.mode)
        if not tables:
            return opening(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H317 original posterior excluded real private hand",
                                  seat, own))
        if not 0 <= stats[1] <= stats[2] <= mass:
            raise AssertionError("H317 exact posterior objective regressed")
        value = tables[seat][own]
        if value not in hand:
            raise AssertionError("H317 illegal final physical card")
        return value


def exact_paired_p(a, b):
    n = a+b
    return (min(1.0, 2*sum(comb(n,k) for k in range(min(a,b)+1))/2**n)
            if n else 1.0)


def first_diagnostics(hist):
    if not hist:
        raise AssertionError("Original SIX always has an opening")
    first = Counter(v for _,v in hist[0][1])
    return {
        "count_rank1": int(first[1] == 1),
        "rank1_all_lost": int(first[1] == 3),
        "future_triple": int(any(first[v] == 3 for v in range(2,11))),
        "any_triple": int(any(first[v] == 3 for v in range(1,11))),
    }


def cohort(start, mode, games=GAMES, audit=GAMES):
    if start not in STARTS or mode not in MODES or not 2 <= games <= GAMES:
        raise ValueError("Frozen SIX 300-deal original H317 cohort only")
    if not 0 <= audit <= games:
        raise ValueError("Invalid source replay audit")
    arms = {
        "H196": champion_standard(6),
        "same_opening_weak": H317Opening(mode),
        "H317": H317CoherentSix(mode),
    }
    totals, witness = Counter(), {}
    for i in range(games):
        seed = start+i
        hands = deal(6, Random(seed))
        assert tuple(map(len,hands)) == (5,)*6
        assert Counter(v for h in hands for v in h) == Counter(
            {v:3 for v in range(1,11)})
        histories, wins = {}, {}
        for label, policy in arms.items():
            won, trace = play(hands, policy, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            wins[label], histories[label] = won, trace
            totals[label+"_wins"] += int(won)
            if i < audit:
                assert (independent_replay(hands, trace)>10) == won
                for _, moves, _ in trace:
                    assert tuple(s for s,_ in moves) == tuple(range(6))
        assert histories["H317"][:3] == histories["same_opening_weak"][:3]
        totals["opening_changed_from_H196"] += int(
            histories["H317"][:3] != histories["H196"][:3])
        totals["round1_changed_from_H196"] += int(
            histories["H317"][0] != histories["H196"][0])
        for label in ("H196", "H317"):
            info = first_diagnostics(histories[label])
            for key,value in info.items():
                totals[label+"_"+key] += value
        first=Counter(v for _,v in histories["H317"][0][1])
        if any(first[v]==3 for v in range(1,7)):
            raise AssertionError("H317 protected first-round rank extinction")
        if len(histories["H317"])>3:
            public = histories["H317"][:3]
            tables, mass, stats = h317_plan(public,mode)
            totals["plan_eligible"] += int(bool(tables))
            totals["complexity_capped"] += int(not tables and stats[0] > CAP)
            if tables:
                assert 0 <= stats[1] <= stats[2] <= mass
                totals["strict_posterior_gain"] += int(stats[2]>stats[1])
                if i < audit:
                    residual = [list(h) for h in hands]
                    for _, moves, _ in public:
                        for seat, value in moves:
                            residual[seat].remove(value)
                    for seat, hand in enumerate(residual):
                        own = tuple(sorted(hand))
                        assert own in tables[seat]
                        assert tables[seat][own] in own
        for label in ("H196","same_opening_weak"):
            if wins["H317"] and not wins[label]:
                totals["rescue_vs_"+label]+=1
                witness.setdefault("rescue_vs_"+label,seed)
            if wins[label] and not wins["H317"]:
                totals["regression_vs_"+label]+=1
                witness.setdefault("regression_vs_"+label,seed)
        if (i+1)%50==0:
            print("H317_PROGRESS",mode,start,i+1,flush=True)
    report = {
        "players":6, "start":start, "mode":mode, "games":games,
        "counts":dict(sorted(totals.items())),
        "paired_exact_p":{
            label: exact_paired_p(totals["rescue_vs_"+label],
                                  totals["regression_vs_"+label])
            for label in ("H196","same_opening_weak")},
        "witness_seeds":witness,
        "rank_one_triple_firewall_exact_pointwise":True,
        "protected_ranks_1_to_6_pointwise":True,
        "initial_original_deck_posterior":True,
        "every_original_game_independently_replayed":audit==games,
        "untouched_holdouts_used":False,
    }
    print("H317_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=MODES)
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    x=p.parse_args()
    cohort(x.start,x.mode,x.games,x.audit)
