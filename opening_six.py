"""Four first-round ownership exceptions distilled from the evolved six-player book.

Human-compressible STANDARD six-player protocol:
 - Round one: default value v belongs to player (v-1) mod 6;
   override just 4->5, 6->4, 7->5, 8->5.
 - Subsequent rounds: normal forward ownership (v-1+r) mod 6.
 - At every round, a genuinely three-copy privately certified uncounted
   value within the next three numbers takes precedence.
 - Then rank owned future, owned obsolete, unowned obsolete, other future,
   all ascending by value.

Uses only own hand, round/target and prior public attributable plays.
An independently derived ablation suggests most of the complex book's
improvement is concentrated in the first reveal; it is not an omniscient
card assignment and not a theorem of optimality.

Development ablation: seeds 82200000 and 82300000, 10000 each.
Untouched frozen cohorts: 82400000 and 82500000, 10000 each.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from evolved_codebook import BookSix, forward

FIRST_ROUND_EXCEPTIONS = {4:5, 6:4, 7:5, 8:5}


@dataclass(frozen=True)
class OpeningSix:
    """Prearranged four-exception first round, then standard forward clock."""
    horizon: int = 3

    def __call__(self, hand, target, history, player, rng):
        if not hand or not 0 <= player < 6:
            raise ValueError("requires one of six active players")
        values = sorted(set(hand))
        round_no = len(history)
        public = Counter(v for _,moves,_ in history for _,v in moves)
        certificates = [v for v in values if target <= v < target+self.horizon
                        and hand.count(v)+public[v] == 3]
        if certificates:
            return certificates[0]
        def owner(v):
            if round_no == 0:
                return FIRST_ROUND_EXCEPTIONS.get(v,(v-1)%6)
            return (v-1+round_no)%6
        groups = (
            [v for v in values if v >= target and owner(v) == player],
            [v for v in values if v < target and owner(v) == player],
            [v for v in values if v < target and owner(v) != player],
            [v for v in values if v >= target and owner(v) != player],
        )
        return next(v for group in groups for v in group)


FROZEN = {
    82400000: (1192,1280,1362,836,748),
    82500000: (1184,1245,1281,799,738),
}


def paired(new, old):
    assert len(new) == len(old) > 1
    n=len(new)
    rescued=sum(a and not b for a,b in zip(new,old))
    regressed=sum(b and not a for a,b in zip(new,old))
    diff=(rescued-regressed)/n
    variance=((rescued+regressed)/n-diff*diff)*n/(n-1)
    return rescued,regressed,100*diff,100*1.96*sqrt(max(variance,0)/n)


def cohort(start, count, audit=0):
    policies={"forward":forward(),"opening_four_exceptions":OpeningSix(),
              "full_book":BookSix()}
    outcomes={k:bytearray(count) for k in policies}
    for k in range(count):
        hands=deal(6,Random(start+k))
        for name,policy in policies.items():
            if k<audit:
                won,hist=play(hands,policy,trace=True,cards_per_turn=1)
                assert (independent_replay(hands,hist)>10)==won
            else:
                won=play(hands,policy,cards_per_turn=1)
            outcomes[name][k]=won
    return outcomes


def report(start,result,full=False):
    old=result["forward"]
    opening=result["opening_four_exceptions"]
    book=result["full_book"]
    rescue,regress,diff,half=paired(opening,old)
    if full:
        assert (sum(old),sum(opening),sum(book),rescue,regress)==FROZEN[start]
    first_regression=next((start+i for i,(a,b) in
                           enumerate(zip(opening,old)) if b and not a),None)
    print("OPENING_SIX",start,"n",len(old),
          "forward",sum(old),"opening",sum(opening),"book",sum(book),
          "opening_vs_forward",(rescue,regress,diff,half),
          "book_vs_opening",paired(book,opening),
          "first_regression",first_regression,flush=True)


def run(full=False):
    starts=(82400000,82500000) if full else (82400000,)
    size=10000 if full else 120
    outputs={key:bytearray() for key in ("forward","opening_four_exceptions","full_book")}
    for start in starts:
        result=cohort(start,size,audit=min(50,size))
        report(start,result,full=full)
        for key in outputs:outputs[key].extend(result[key])
    print("OPENING_COMBINED",len(outputs["forward"]),
          {key:sum(v) for key,v in outputs.items()},
          "opening_vs_forward",paired(outputs["opening_four_exceptions"],
                                      outputs["forward"]),
          "book_vs_opening",paired(outputs["full_book"],
                                   outputs["opening_four_exceptions"]),flush=True)


if __name__ == "__main__":
    import sys
    run(full="--full" in sys.argv)
