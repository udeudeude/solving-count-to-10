"""Three-symbol, deliberately noisy first-round beacon for SIX STANDARD.

Seat 0 prefers a retained-one beacon using 10, then 9, then 8.
The ordinary RebalancedSix opening is suppressed on natural high symbols.
If all five starting cards lie in {8,9,10}, suppression is impossible:
the remaining 126 physically distinct hands produce a false signal.
A 10 remains a perfect certificate. No after-deal discussion is needed.

Do not combine this opening with an old-opening Bayesian posterior.
"""
from dataclasses import dataclass
from itertools import combinations
from collections import Counter
from math import sqrt
from random import Random
import sys

from game import deal, play
from rebalanced_six import RebalancedSix
from alphabet_beacon_six import AlphabetBeaconSix
from beacon_yield_six import BeaconYieldSix
from final_round_reservation import independent_replay

BASE = RebalancedSix()


@dataclass(frozen=True)
class TernaryBeaconSix:
    priority: tuple = (10, 9, 8)

    def __post_init__(self):
        if self.priority not in ((10, 9, 8), (10, 8, 9)):
            raise ValueError("only the two predeclared 8/9 priorities")

    def __call__(self, hand, target, history, player, rng):
        original = BASE(hand, target, history, player, rng)
        if not history and player == 0:
            if original == 1 and hand.count(1) == 1:
                for symbol in self.priority:
                    if symbol in hand:
                        return symbol
            if original in self.priority:
                # Only emit a reserved symbol without the private 1 when
                # there is literally no nonreserved card in the hand.
                escape = [v for v in hand if v not in self.priority]
                if escape:
                    return min(escape)
                # Five cards cannot all be 10, so preserve the perfect
                # primary-10 certificate even on a no-escape hand.
                return min(v for v in hand if v != 10)
            return original

        if (len(history) != 1 or target != 1
                or dict(history[0][1]).get(0) not in self.priority):
            return original
        if player == 0:
            # On the 126 false-symbol hands, no retained 1 exists.
            return 1 if 1 in hand else original
        if original != 1:
            return original
        alternatives = tuple(v for v in hand if v != 1)
        if not alternatives:
            raise AssertionError("remaining hand cannot contain four 1s")
        replacement = BASE(alternatives, target, history, player, rng)
        if replacement == 1 or replacement not in hand:
            raise AssertionError("publicly coordinated replacement illegal")
        return replacement


def paired(new, old):
    n = len(new)
    if n < 2 or len(old) != n:
        raise ValueError("paired equal-size results required")
    rescue = sum(bool(a) and not bool(b) for a,b in zip(new,old))
    regress = sum(bool(b) and not bool(a) for a,b in zip(new,old))
    diff = (rescue-regress)/n
    var = ((rescue+regress)/n-diff*diff)*n/(n-1)
    return (rescue, regress, round(100*diff,5),
            round(196*sqrt(max(0,var)/n),5))


def cohort(start, n, audit=40):
    variants = {
        "single_10": BeaconYieldSix(),
        "double_10_8": AlphabetBeaconSix(8),
        "double_10_9": AlphabetBeaconSix(9),
        "triple_10_9_8": TernaryBeaconSix((10,9,8)),
        "triple_10_8_9": TernaryBeaconSix((10,8,9)),
    }
    result = {name:bytearray(n) for name in variants}
    examples = {}
    for i in range(n):
        seed = start+i
        hands = deal(6, Random(seed))
        for name, policy in variants.items():
            if i < audit:
                won,hist = play(hands,policy,Random(seed+10_000_000),
                                trace=True,cards_per_turn=1)
                assert (independent_replay(hands,hist)>10) == won
                assert all(len(moves)==6 for _,moves,_ in hist)
                if name.startswith("triple_") and hist[0][2] == 1:
                    code = dict(hist[0][1]).get(0)
                    if code in (8,9,10) and 1 in hands[0]:
                        assert len(hist)>1
                        assert dict(hist[1][1])[0]==1
                        assert sum(v==1 for _,v in hist[1][1])==1
            else:
                won=play(hands,policy,Random(seed+10_000_000),
                         cards_per_turn=1)
            result[name][i]=won
    for name, values in result.items():
        print("TERNARY_WINS",start,n,name,sum(values),flush=True)
    reference = result["double_10_9"]
    for name in variants:
        if name=="double_10_9": continue
        obs=result[name]
        first_rescue=next((start+i for i,(a,b) in enumerate(zip(obs,reference))
                            if a and not b),None)
        first_regress=next((start+i for i,(a,b) in enumerate(zip(obs,reference))
                             if b and not a),None)
        print("TERNARY_PAIRED",start,n,name,"vs double_10_9",
              paired(obs,reference),"rescue_seed",first_rescue,
              "regression_seed",first_regress,flush=True)
    print("TERNARY_PAIR_AGAINST_EIGHT", start, n,
          paired(result["triple_10_9_8"],result["double_10_8"]),flush=True)
    return result


if __name__=="__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 231600000,
           int(sys.argv[2]) if len(sys.argv)>2 else 1000,
           int(sys.argv[3]) if len(sys.argv)>3 else 40)
