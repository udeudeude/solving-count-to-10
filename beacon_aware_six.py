"""Opening-correct SIX Bayesian continuation after the *public beacon* protocol.

Every player agrees before dealing to BeaconYieldSix for the first three
rounds, including its conditional second-round 1 lock. At the fourth round,
two, three, or four publicly nominated responders consult a common exact
physical-card posterior. A decision sees only its own remaining pair, the
attributed public history and target. All other hands are counterfactual.

CRITICAL: RebalancedSix and RebalancedSix+yield posteriors are WRONG on
the beacon branch; posterior conditioning MUST use BeaconYieldSix itself.
The existing BookSix computational champion is a separate control.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from beacon_yield_six import BeaconYieldSix
from best_fourth_six import BestValueFourthSix, public_best_fourth
from final_round_reservation import independent_replay
from game import deal, play
from joint_six import public_team_plan
from opening_aware_meta_fourth_six import OpeningAwareMetaFourthSix
from public_meta_team_six import best_public_nomination
from yield_opening_aware_six import YIELD_REBALANCED, YieldOpeningAwareSix

# Stable identity across seats and runs, also a stable cache key.
BEACON = BeaconYieldSix()


@dataclass(frozen=True)
class BeaconAwareSix:
    responders: int = 4

    def __post_init__(self):
        if self.responders not in (2, 3, 4):
            raise ValueError("the public team has two, three or four responders")

    def __call__(self, hand, target, history, player, rng):
        default = BEACON(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return default
        removed = Counter(v for _, moves, _ in history for _, v in moves)
        if any(removed[v] == 3 for v in range(target, 11)):
            return default

        if self.responders == 2:
            seats, actions, _ = public_team_plan(history, "fixed", BEACON)
        else:
            _, seats, actions, _ = best_public_nomination(history, base=BEACON)
        pair = tuple(sorted(hand))
        if player in seats:
            if pair not in actions.get(player, {}):
                raise AssertionError(("true private pair absent from beacon posterior",
                                      player, pair))
            return actions[player][pair]
        if self.responders == 4:
            fourth, options, _ = public_best_fourth(history, BEACON)
            if player == fourth:
                if pair not in options:
                    raise AssertionError(("actual fourth pair missing from posterior",
                                          player, pair))
                return options[pair]
        return default


def paired(new, old):
    if len(new) != len(old) or len(new) < 2:
        raise ValueError("same nontrivial paired cohort required")
    n = len(new)
    rescues = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regressions = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    delta = (rescues - regressions) / n
    var = ((rescues + regressions)/n - delta*delta)*n/(n-1)
    return (rescues, regressions, round(100*delta, 5),
            round(196*sqrt(max(0,var)/n), 5))


def cohort(start, count, audit=12, names=None):
    strategies = {
        "book_champion": BestValueFourthSix(),
        "rebalanced_four": OpeningAwareMetaFourthSix(),
        "yield_four": YieldOpeningAwareSix(4),
        "beacon_simple": BEACON,
        "beacon_two": BeaconAwareSix(2),
        "beacon_three": BeaconAwareSix(3),
        "beacon_four": BeaconAwareSix(4),
    }
    names = tuple(strategies) if names is None else tuple(names)
    if not names or len(set(names)) != len(names) or any(n not in strategies for n in names):
        raise ValueError("invalid comparison arms")
    outcome = {n:bytearray(count) for n in names}
    first_changes = {}
    for k in range(count):
        seed = start + k
        hands = deal(6, Random(seed))
        beacon_open = None
        for name in names:
            policy = strategies[name]
            if k < audit:
                won, transcript = play(hands, policy, Random(seed+10000000),
                                       cards_per_turn=1, trace=True)
                assert (independent_replay(hands, transcript)>10) == won
                assert all(len(moves) == 6 for _, moves, _ in transcript)
                if name.startswith("beacon_"):
                    if beacon_open is None:
                        beacon_open = transcript[:3]
                    else:
                        assert transcript[:3] == beacon_open, (
                            "Bayesian optimization changed the agreed opening",name,seed)
            else:
                won = play(hands, policy, Random(seed+10000000),
                           cards_per_turn=1)
            outcome[name][k] = won
        if "beacon_four" in names:
            for n in names:
                if n == "beacon_four":
                    continue
                a,b=outcome["beacon_four"][k],outcome[n][k]
                if a != b:
                    first_changes.setdefault((n,bool(a)),seed)
    for n,results in outcome.items():
        print("BEACON_AWARE_WINS",start,count,n,sum(results),flush=True)
    for comparison in ("beacon_simple","beacon_two","beacon_three",
                       "yield_four","rebalanced_four","book_champion"):
        if comparison in names and "beacon_four" in names:
            print("BEACON_AWARE_PAIRED",start,count,
                  "four_vs",comparison,paired(outcome["beacon_four"],outcome[comparison]),
                  "rescue_seed",first_changes.get((comparison,True)),
                  "regression_seed",first_changes.get((comparison,False)),
                  flush=True)
    return outcome


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=12)
    p.add_argument("--arms",default="book_champion,rebalanced_four,yield_four,beacon_simple,beacon_two,beacon_three,beacon_four")
    args=p.parse_args()
    cohort(args.start,args.count,audit=min(args.audit,args.count),
           names=args.arms.split(","))
