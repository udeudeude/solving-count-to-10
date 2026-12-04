"""Alternative zero-error high-card codewords for SIX STANDARD.

Seat 0's ordinary RebalancedSix opening has no natural 10, and its natural
7/8/9 openings are restricted to extraordinarily high fallback hands.
Suppress those fallback moves, then any opening (0, signal) certifies that
seat 0 retained exactly one 1. An identical second-round 1 lock follows.

Each variant is a *different* pre-deal convention. Do NOT attach BookSix
or beacon-ten Bayesian posteriors to this changed opening.
"""
from dataclasses import dataclass
from math import sqrt
from random import Random
import sys

from game import deal, play
from rebalanced_six import RebalancedSix
from final_round_reservation import independent_replay

REBALANCED = RebalancedSix()


@dataclass(frozen=True)
class HighBeaconSix:
    signal: int = 10

    def __post_init__(self):
        if self.signal not in (7, 8, 9, 10):
            raise ValueError("first-round unreachable codewords must be 7..10")

    def __call__(self, hand, target, history, player, rng):
        ordinary = REBALANCED(hand, target, history, player, rng)
        if not history and player == 0:
            if ordinary == 1 and hand.count(1) == 1 and self.signal in hand:
                return self.signal
            # Remove the natural high-card fallback ambiguity. This branch
            # occurs only when all five cards are >= signal, with at least
            # one strictly greater card (only three copies per number).
            if ordinary == self.signal:
                alternatives = [v for v in hand if v > self.signal]
                if not alternatives:
                    raise AssertionError("five-card all-signal hand impossible")
                return min(alternatives)
            return ordinary

        if (len(history) != 1 or target != 1
                or dict(history[0][1]).get(0) != self.signal):
            return ordinary
        if player == 0:
            if hand.count(1) != 1:
                raise AssertionError("high beacon did not certify a sole 1")
            return 1
        if ordinary != 1:
            return ordinary
        alternatives = tuple(v for v in hand if v != 1)
        if not alternatives:
            raise AssertionError("four cards cannot all be 1")
        replacement = REBALANCED(alternatives, target, history, player, rng)
        if replacement == 1 or replacement not in hand:
            raise AssertionError("invalid high-beacon alternative")
        return replacement


def paired(new, old):
    n = len(new)
    if n < 2 or n != len(old):
        raise ValueError("equal paired cohorts needed")
    rescue = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regress = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    d = (rescue-regress)/n
    variance = ((rescue+regress)/n-d*d)*n/(n-1)
    return rescue, regress, round(100*d, 5), round(196*sqrt(max(0, variance)/n), 5)


def cohort(start, n, audit=40):
    variants = {s: HighBeaconSix(s) for s in (7, 8, 9, 10)}
    results = {s: bytearray(n) for s in variants}
    first = {}
    signals = {s: 0 for s in variants}
    for k in range(n):
        seed = start + k
        hands = deal(6, Random(seed))
        for s, policy in variants.items():
            if k < audit:
                won, history = play(hands, policy, Random(seed+10_000_000),
                                    cards_per_turn=1, trace=True)
                assert (independent_replay(hands, history) > 10) == won
                assert all(len(moves) == 6 for _, moves, _ in history)
                if history[0][1][0] == (0, s):
                    signals[s] += 1
                    assert hands[0].count(1) == 1
                    if history[0][2] == 1:
                        assert dict(history[1][1])[0] == 1
                        assert sum(v == 1 for _, v in history[1][1]) == 1
            else:
                won = play(hands, policy, Random(seed+10_000_000),
                           cards_per_turn=1)
            results[s][k] = won
        for s in (7,8,9):
            if results[s][k] != results[10][k]:
                first.setdefault((s, bool(results[s][k])), seed)
    for s in variants:
        print("HIGH_BEACON_WINS", start, n, s, sum(results[s]),
              "audited_signals", signals[s], flush=True)
    for s in (7,8,9):
        print("HIGH_BEACON_PAIRED", start, n, "challenger", s,
              "reference", 10, "stats", paired(results[s], results[10]),
              "first_rescue", first.get((s,True)),
              "first_regression", first.get((s,False)), flush=True)
    return results


if __name__ == "__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 206600000,
           int(sys.argv[2]) if len(sys.argv)>2 else 6000,
           int(sys.argv[3]) if len(sys.argv)>3 else 40)
