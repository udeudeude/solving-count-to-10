"""Opening-correct Bayesian continuation for the verified SIX Rebalanced+yield.

The source of every hypothetical hand is the SAME prearranged opening:
RebalancedSix plus the sole, conditional first-round player-0 1->10 sacrifice.
Public actions are attributable. No player sees other actual hands, and no
communication or private-hand disclosure occurs after dealing.

This is a computational candidate, not an established champion.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from math import sqrt
import sys

from best_fourth_six import BestValueFourthSix, public_best_fourth
from final_round_reservation import independent_replay
from game import deal, play
from joint_six import public_team_plan
from opening_aware_meta_fourth_six import OpeningAwareMetaFourthSix
from public_meta_team_six import best_public_nomination
from rebalanced_six import RebalancedSix
from yield_rebalanced_factorial import YieldWithOpening

# Preserve object identity for caches indexed by the known deterministic prior.
YIELD_REBALANCED = YieldWithOpening(RebalancedSix())


@dataclass(frozen=True)
class YieldOpeningAwareSix:
    responders: int = 4

    def __post_init__(self):
        if self.responders not in (2, 3, 4):
            raise ValueError("choose two, three or four public Bayesian responders")

    def __call__(self, hand, target, history, player, rng):
        old = YIELD_REBALANCED(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        exposed = Counter(v for _, moves, _ in history for _, v in moves)
        if any(exposed[v] == 3 for v in range(target, 11)):
            return old

        if self.responders == 2:
            seats, actions, _ = public_team_plan(
                history, "fixed", YIELD_REBALANCED)
        else:
            _, seats, actions, _ = best_public_nomination(
                history, base=YIELD_REBALANCED)

        pair = tuple(sorted(hand))
        if player in seats:
            if pair not in actions.get(player, {}):
                raise AssertionError(
                    ("actual private pair missing in opening-correct team", player, pair))
            return actions[player][pair]
        if self.responders == 4:
            fourth, choices, _ = public_best_fourth(
                history, YIELD_REBALANCED)
            if player == fourth:
                if pair not in choices:
                    raise AssertionError(
                        ("actual fourth pair absent from opening-correct plan",
                         player, pair))
                return choices[pair]
        return old


def paired(new, old):
    n = len(new)
    if n < 2 or len(old) != n:
        raise ValueError("paired vectors need equal size >=2")
    rescue = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regression = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    delta = (rescue-regression)/n
    variance = ((rescue+regression)/n-delta*delta)*n/(n-1)
    return (rescue, regression, round(100*delta, 5),
            round(196*sqrt(max(variance, 0)/n), 5))


def cohort(start, n, audit=12, names=None):
    available = {
        "book_champion": BestValueFourthSix(),
        "rebalanced_four": OpeningAwareMetaFourthSix(),
        "yield_simple": YIELD_REBALANCED,
        "yield_two": YieldOpeningAwareSix(2),
        "yield_three": YieldOpeningAwareSix(3),
        "yield_four": YieldOpeningAwareSix(4),
    }
    names = tuple(available) if names is None else tuple(names)
    if not names or any(name not in available for name in names):
        raise ValueError("unknown comparison arm")
    policies = {name: available[name] for name in names}
    outcomes = {name: bytearray(n) for name in names}
    changes = {}
    for k in range(n):
        seed = start+k
        hands = deal(6, Random(seed))
        reference_opening = None
        for name, policy in policies.items():
            # This audit runs on the first few deals, not on hidden policy inputs.
            if k < audit:
                won, history = play(hands, policy, Random(seed+10000000),
                                    cards_per_turn=1, trace=True)
                assert (independent_replay(hands, history)>10) == won
                assert all(len(moves) == 6 for _,moves,_ in history)
                if name.startswith("yield_"):
                    if reference_opening is None:
                        reference_opening = history[:3]
                    else:
                        assert history[:3] == reference_opening
            else:
                won = play(hands, policy, Random(seed+10000000),
                           cards_per_turn=1)
            outcomes[name][k] = won
        for name in names:
            if name == "yield_four":
                for incumbent in ("yield_three", "yield_two", "yield_simple",
                                  "rebalanced_four", "book_champion"):
                    if incumbent not in outcomes:
                        continue
                    a,b = outcomes[name][k], outcomes[incumbent][k]
                    if a != b:
                        changes.setdefault((incumbent, bool(a)), seed)
    for name, outcomes_i in outcomes.items():
        print("YIELD_AWARE_WINS",start,n,name,sum(outcomes_i),flush=True)
    for challenger in ("yield_two","yield_three","yield_four"):
        if challenger not in outcomes:
            continue
        for incumbent in ("yield_simple","yield_two","yield_three",
                          "rebalanced_four","book_champion"):
            if incumbent not in outcomes or incumbent == challenger:
                continue
            print("YIELD_AWARE_PAIRED",start,n,challenger,incumbent,
                  paired(outcomes[challenger],outcomes[incumbent]),
                  "four_rescue_seed",changes.get((incumbent,True)),
                  "four_regression_seed",changes.get((incumbent,False)),
                  flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--arms", default="book_champion,rebalanced_four,yield_simple,yield_two,yield_three,yield_four")
    parser.add_argument("--audit", type=int, default=12)
    args = parser.parse_args()
    cohort(args.start, args.count, audit=min(args.count,args.audit),
           names=args.arms.split(","))
