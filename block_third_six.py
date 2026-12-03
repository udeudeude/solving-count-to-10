"""Three-seat six-player Bayesian policy with a coordinated block-optimized pair.

Two nominated seats publicly reconstruct the same pairwise-flip-improved
contingent team map; a third named seat separately takes its exact private
best response to THOSE maps.  Only three prior attributable rounds and its
own remaining pair enter the third-seat posterior.  Other players use BookSix.
This is a paired-block alternative to ThirdSix, not a claim of dominance over
ThirdSix: their original two-seat prescriptions differ.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from block_six import BlockSix, public_block_plan
from evolved_codebook import BookSix
from game import deal, play
from final_round_reservation import independent_replay
from third_six import ThirdSix, third_seat, third_scores


@dataclass(frozen=True)
class BlockThirdSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("posterior assumes exactly BookSix opening")

    def __call__(self, hand, target, history, player, rng):
        previous = BlockSix(self.base)(hand,target,history,player,rng)
        if (len(history)!=3 or len(hand)!=2 or hand[0]==hand[1]
                or player!=third_seat(target)):
            return previous
        played=Counter(v for _,moves,_ in history for _,v in moves)
        if any(played[v]==3 for v in range(target,11)):
            return previous
        w0,w1,norm=third_scores(
            hand,target,history,player,plan_builder=public_block_plan)
        if norm<=0:
            raise AssertionError("no posterior worlds compatible with public play")
        if hand[0]==previous and w1>w0:
            return hand[1]
        if hand[1]==previous and w0>w1:
            return hand[0]
        return previous


def cohort(start,n,audit=10):
    policies={"third":ThirdSix(),"block_third":BlockThirdSix()}
    results={name:bytearray(n) for name in policies}
    for k in range(n):
        hands=deal(6,Random(start+k))
        for name, policy in policies.items():
            if k<audit:
                won,trace=play(hands,policy,trace=True,cards_per_turn=1)
                if (independent_replay(hands,trace)>10)!=won:
                    raise AssertionError("invalid replay")
            else:
                won=play(hands,policy,cards_per_turn=1)
            results[name][k]=won
    return results


def report(start,out):
    old,new=out["third"],out["block_third"]
    rescues=sum(a and not b for a,b in zip(new,old))
    regress=sum(b and not a for a,b in zip(new,old))
    n=len(old)
    difference=(rescues-regress)/n
    variance=((rescues+regress)/n-difference*difference)*n/(n-1)
    half=1.96*sqrt(max(0,variance)/n)
    first_rescue=next((start+i for i,(a,b) in enumerate(zip(new,old))
                       if a and not b),None)
    first_regress=next((start+i for i,(a,b) in enumerate(zip(new,old))
                        if b and not a),None)
    print("SIX_BLOCK_THIRD",start,"n",n,
          "third",sum(old),"block_third",sum(new),
          "rescues",rescues,"regressions",regress,
          "paired_gain_pp",round(100*difference,4),
          "paired_95half_pp",round(100*half,4),
          "rescue_witness",first_rescue,"regression_witness",first_regress,
          flush=True)


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 89500000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 100
    report(start,cohort(start,n))
