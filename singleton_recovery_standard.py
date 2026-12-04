"""Session 59: public singleton collision recovery in FOUR/FIVE/SIX STANDARD.

Mathematical certificate: if exactly two copies of current target have
appeared publicly, exactly one physical copy remains in the entire game.
The holder may reveal it without collision. This is a global public
certificate, distinct from a private three-copy monopoly certificate.

Never inspect other players' hands. The first three (SIX) or four (FIVE)
rounds remain literally unchanged when evaluating advanced posteriors.
The speculative-next arm intentionally risks burning a unique future card.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from math import sqrt

from game import deal, play
from reverse_clock import MovingClock
from rank_absence_standard import RankedPluralityRescue
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class SingletonRecovery:
    base: object
    earliest_round: int = 0
    prefetch: int = 0

    def __post_init__(self):
        if self.earliest_round < 0 or self.prefetch not in (0, 1, 2):
            raise ValueError("invalid recovery configuration")

    def __call__(self, hand, target, history, player, rng):
        if len(history) < self.earliest_round:
            return self.base(hand, target, history, player, rng)
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        # Certifiably unique globally: one remaining physical target card.
        if shown[target] == 2 and target in hand:
            return target
        chosen = self.base(hand, target, history, player, rng)
        # Deliberately dubious wild counterfactual: advance a singleton
        # successor before it becomes the target, despite the risk of
        # burning the game's final copy and making success impossible.
        if self.prefetch and target not in hand:
            for future in range(target + 1, min(10, target + self.prefetch) + 1):
                if shown[future] == 2 and future in hand:
                    return future
        return chosen


def strategies(players, advanced=False):
    if players not in (4, 5, 6):
        raise ValueError("FOUR/FIVE/SIX STANDARD only")
    if players == 4:
        base = RankedPluralityRescue()
        earliest = 0
    elif advanced and players == 5:
        from fifth_five import FifthFive
        base, earliest = FifthFive(), 4
    elif advanced and players == 6:
        from best_fourth_six import BestValueFourthSix
        base, earliest = BestValueFourthSix(), 3
    else:
        base = MovingClock(players, step=-1, horizon=1, reroute="all")
        earliest = 0
    return {
        "base": base,
        "singleton": SingletonRecovery(base, earliest),
        "prefetch1": SingletonRecovery(base, earliest, 1),
        "prefetch2": SingletonRecovery(base, earliest, 2),
    }


def paired(new, old):
    assert len(new) == len(old) and len(old) > 1
    n = len(old)
    rescue = sum(bool(x) and not bool(y) for x, y in zip(new, old))
    regression = sum(bool(y) and not bool(x) for x, y in zip(new, old))
    delta = (rescue-regression)/n
    var = ((rescue+regression)/n - delta**2)*n/(n-1)
    return rescue, regression, round(delta*100, 6), round(196*sqrt(max(0,var)/n),6)


def cohort(players, start, count, advanced=False, audit=25):
    policy = strategies(players, advanced)
    results = {name:bytearray(count) for name in policy}
    first = {}
    activations = {name:0 for name in policy}
    for k in range(count):
        seed = start+k
        hands = deal(players, Random(seed))
        old_trace = None
        for name, p in policy.items():
            won, trace = play(hands, p, Random(seed + 10_000_000),
                              trace=True, cards_per_turn=1)
            results[name][k] = int(won)
            if name == "base":
                old_trace = trace
            if k < audit:
                assert (independent_replay(hands, trace) > 10) == won
                remaining = [list(h) for h in hands]
                for r, (target, moves, _after) in enumerate(trace):
                    if r and target <= 10:
                        used = Counter(v for _, choices, _ in trace[:r]
                                       for _, v in choices)
                        if used[target] == 2:
                            holders = [p for p, h in enumerate(remaining)
                                       if target in h]
                            assert len(holders) == 1, (players, seed, r, holders)
                            if r >= p.earliest_round if isinstance(p, SingletonRecovery) else False:
                                assert dict(moves)[holders[0]] == target
                    for seat,value in moves:
                        remaining[seat].remove(value)
                if advanced and players == 6:
                    assert old_trace[:3] == trace[:3]
                if advanced and players == 5:
                    assert old_trace[:4] == trace[:4]
            if name != "base" and trace != old_trace:
                activations[name] += 1
            if name != "base" and results[name][k] != results["base"][k]:
                first.setdefault((name, "rescue" if won else "regression"), seed)
    print("SINGLETON_COHORT",players,start,count,"advanced",advanced,
          "reference",sum(results["base"]),flush=True)
    for name in policy:
        if name == "base": continue
        print("SINGLETON_ARM",name,"wins",sum(results[name]),
              "paired",paired(results[name],results["base"]),
              "changed_transcripts",activations[name],
              "first_rescue",first.get((name,"rescue")),
              "first_regression",first.get((name,"regression")),flush=True)
    return results


if __name__ == "__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--advanced",action="store_true")
    parser.add_argument("--audit",type=int,default=25)
    args=parser.parse_args()
    cohort(args.players,args.start,args.count,
           advanced=args.advanced,audit=args.audit)
