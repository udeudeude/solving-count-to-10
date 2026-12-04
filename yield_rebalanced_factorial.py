"""Frozen 2x2 opening factorial for SIX STANDARD: Book/Rebalanced x yield10.

Test whether the independently confirmed BookSix-specific yield-ten rule
transfers to RebalancedSix, or whether opening ownership interactions reverse
its effect. Only own initial cards/public transcript/seat are visible to
the policies. NO Bayesian endgame posterior is reused.
"""
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from evolved_codebook import BookSix
from rebalanced_six import RebalancedSix
from target_yield_six import SacrificeTen
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class YieldWithOpening:
    base: object

    def __call__(self, hand, target, history, player, rng):
        original = self.base(hand, target, history, player, rng)
        if (not history and target == 1 and player == 0
                and original == 1 and hand.count(1) == 1
                and 10 in hand):
            return 10
        return original


def policies():
    original = BookSix()
    revision = RebalancedSix()
    return {
        "Book": original,
        "BookYield": YieldWithOpening(original),
        "Rebalanced": revision,
        "RebalancedYield": YieldWithOpening(revision),
    }


def weighted_effect(values):
    n = len(values)
    if n < 2:
        raise ValueError("requires at least two independent paired deals")
    mean = sum(values)/n
    sq = sum(v*v for v in values)/n
    variance = max(0, sq-mean*mean)*n/(n-1)
    return 100*mean, 196*sqrt(variance/n)


def summarize(wins, left, right):
    a, b = wins[left], wins[right]
    rescue = sum(x and not y for x,y in zip(a,b))
    regression = sum(y and not x for x,y in zip(a,b))
    delta, half = weighted_effect([int(x)-int(y) for x,y in zip(a,b)])
    return (left, right, sum(a), sum(b), rescue, regression,
            round(delta,5), round(half,5))


def cohort(start, count=30000, audit=30):
    methods = policies()
    wins = {name: bytearray() for name in methods}
    first = {}
    for i in range(count):
        seed = start+i
        hands = deal(6, Random(seed))
        for name, method in methods.items():
            if i < audit:
                victory, history = play(hands, method, trace=True,
                                        cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == victory
                assert all(len(moves)==6 for _,moves,_ in history)
                if name == "BookYield":
                    assert history == play(hands,SacrificeTen(6),
                                           trace=True,cards_per_turn=1)[1]
            else:
                victory = play(hands,method,cards_per_turn=1)
            wins[name].append(victory)
    print("YIELD_FACTORIAL",start,count,
          {name:sum(w) for name,w in wins.items()},flush=True)
    for a,b in (("BookYield","Book"),
                ("Rebalanced","Book"),
                ("RebalancedYield","Rebalanced"),
                ("RebalancedYield","BookYield"),
                ("RebalancedYield","Book")):
        print("YIELD_PAIR",start,*summarize(wins,a,b),flush=True)
    effects = [int(wins["RebalancedYield"][i])
               -int(wins["Rebalanced"][i])
               -int(wins["BookYield"][i])
               +int(wins["Book"][i])
               for i in range(count)]
    estimate, half = weighted_effect(effects)
    positive = next((start+i for i,v in enumerate(effects) if v>0),None)
    negative = next((start+i for i,v in enumerate(effects) if v<0),None)
    print("YIELD_INTERACTION",start,count,"factorial_pp",
          round(estimate,5),"paired_95_half_pp",round(half,5),
          "first_positive",positive,"first_negative",negative,flush=True)
    return wins


if __name__ == "__main__":
    import sys
    cohort(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 30000)
