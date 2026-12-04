"""Six-player PUBLIC-BEACON response to the established yield-ten opening.

Under RebalancedSix, seat 0 can never ordinarily reveal 10 in round one.
Thus, under YIELD_REBALANCED, an attributed opening (0,10) is an
*unambiguous public certificate* that seat 0 still holds exactly one 1.
If the first round stalled at 1, coordinate the second round as follows:
seat 0 reveals its 1, while every other seat avoids 1, if held.
This guarantees round-two progress past 1 without private communication.

No knowledge of another player's actual hand enters this policy.
Subsequent rounds revert to the frozen RebalancedSix+yield opening.
Do NOT attach an old-opening Bayesian posterior without recomputation.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from yield_opening_aware_six import YIELD_REBALANCED


@dataclass(frozen=True)
class BeaconYieldSix:
    def __call__(self, hand, target, history, player, rng):
        original = YIELD_REBALANCED(hand, target, history, player, rng)
        if (len(history) != 1 or target != 1
                or dict(history[0][1]).get(0) != 10):
            return original

        # A first-round seat-0 10 proves a yielded sole 1, not merely
        # a probabilistic signal. Seat 0's retained 1 is still available.
        if player == 0:
            if hand.count(1) != 1:
                raise AssertionError("public beacon contradicts actual private 1")
            return 1

        # Other seats do NOT reveal whether they have 1; the rule merely
        # changes which card they reveal under the public beacon.
        if original != 1:
            return original
        alternatives = tuple(v for v in hand if v != 1)
        if not alternatives:
            raise AssertionError("impossible 4-card remainder of only 1s")
        replacement = YIELD_REBALANCED(
            alternatives, target, history, player, rng)
        if replacement == 1 or replacement not in hand:
            raise AssertionError("illegal beacon replacement")
        return replacement


def paired(new, old):
    n = len(new)
    if n < 2 or n != len(old):
        raise ValueError("paired game results required")
    rescued = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regressed = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    d = (rescued-regressed)/n
    variance = ((rescued+regressed)/n-d*d)*n/(n-1)
    return rescued, regressed, round(100*d,5), round(196*sqrt(variance/n),5)


def cohort(start, n, audit=40):
    base = YIELD_REBALANCED
    candidate = BeaconYieldSix()
    old, new = bytearray(n), bytearray(n)
    changed = 0
    for i in range(n):
        seed = start+i
        hands = deal(6, Random(seed))
        for j, policy in enumerate((base, candidate)):
            if i < audit:
                won, history = play(
                    hands, policy, cards_per_turn=1, trace=True)
                assert (independent_replay(hands, history) > 10) == won
                assert all(len(moves) == 6 for _,moves,_ in history)
                if j == 0:
                    base_opening = history[0]
                else:
                    assert history[0] == base_opening
                    if (base_opening[1][0] == (0, 10)
                            and base_opening[2] == 1):
                        assert len(history) > 1
                        assert dict(history[1][1])[0] == 1
                        assert sum(v == 1 for _, v in history[1][1]) == 1
                        assert history[1][2] >= 2
            else:
                won = play(hands, policy, cards_per_turn=1)
            (old if j == 0 else new)[i] = won
        if i < audit and base_opening[1][0] == (0, 10):
            changed += 1
    rescued, regressed, effect, half = paired(new, old)
    first_rescue = next((start+i for i,(a,b) in enumerate(zip(new,old))
                         if a and not b), None)
    first_regression = next((start+i for i,(a,b) in enumerate(zip(new,old))
                             if b and not a), None)
    print("SIX_BEACON", start, n, "baseline", sum(old), "beacon", sum(new),
          "rescue", rescued, "regression", regressed,
          "paired_gain_pp", effect, "paired_95_half_pp", half,
          "first_rescue", first_rescue, "first_regression", first_regression,
          "audited_beacon_openings", changed, flush=True)
    return old, new


if __name__ == "__main__":
    import sys
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 183600000
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
    audit = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    cohort(start, count, audit)
