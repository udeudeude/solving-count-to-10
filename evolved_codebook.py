"""Evolved, asymmetric ownership codebook for six-player STANDARD Count to 10.

This is a PREARRANGED and legal decentralized protocol: each seat sees its
own hand, current target, public attributable transcript and round number.
The 5x10 table maps (zero-indexed round, number) -> designated owner. It was
selected by a C++ stochastic search on 12,000 training deals at 81100000
and 10,000 development deals at 81200000, then frozen BEFORE these
independent holdouts (81500000 and 81600000, 10,000 each).

No opposing hidden cards or after-deal communication are permitted.
The table is not a universally optimal codebook. It is a more expressive
alternative to the earlier clock-phase grids. Current computational
six-player champion remains a separate control pending DIRECT paired tests.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS
from final_round_reservation import independent_replay

BOOK = (
    (0, 1, 2, 5, 4, 4, 5, 5, 2, 3),
    (1, 2, 3, 4, 5, 2, 1, 5, 3, 4),
    (3, 4, 5, 5, 0, 1, 2, 3, 4, 5),
    (0, 2, 3, 2, 1, 3, 3, 4, 5, 2),
    (5, 4, 1, 2, 1, 3, 1, 2, 5, 2),
)


@dataclass(frozen=True)
class BookSix:
    horizon: int = 3

    def __call__(self, hand, target, history, player, rng):
        if not 0 <= player < 6 or not hand:
            raise ValueError("requires one of six active players")
        round_no = len(history)
        if not 0 <= round_no < 5:
            raise ValueError("six-player standard game has at most five rounds")
        vals = sorted(set(hand))
        discarded = Counter(v for _, moves, _ in history for _, v in moves)
        certified = [v for v in vals if target <= v < target+self.horizon
                     and hand.count(v) + discarded[v] == 3]
        if certified:
            return certified[0]
        owned = lambda v: BOOK[round_no][v-1] == player
        groups = (
            [v for v in vals if v >= target and owned(v)],
            [v for v in vals if v < target and owned(v)],
            [v for v in vals if v < target and not owned(v)],
            [v for v in vals if v >= target and not owned(v)],
        )
        return next(v for group in groups for v in group)


def forward():
    NUMBER_OF_PLAYERS[0] = 6
    return coordinated(horizon=3, certificate_first=True)


def paired(new, old):
    assert len(new) == len(old) > 1
    n = len(new)
    rescued = sum(a and not b for a, b in zip(new, old))
    regressed = sum(b and not a for a, b in zip(new, old))
    d = (rescued - regressed) / n
    var = ((rescued + regressed)/n - d*d)*n/(n-1)
    return rescued, regressed, 100*d, 100*1.96*sqrt(max(var,0)/n)


# Frozen native C++ simulation outcomes, now reproduced independently
# using the original Python game engine in GitHub Actions.
FROZEN = {
    81500000: (1182, 1356, 1073, 899),
    81600000: (1152, 1331, 1068, 889),
}


def cohort(start, count, audit=0, include_exact=False):
    old = forward()
    choices = {"forward": old, "codebook": BookSix()}
    if include_exact:
        from exact_expectation import ExactExpectationDecision
        from bayesian_endgame import champion
        choices["exact_incumbent"] = ExactExpectationDecision(champion(), "target")
        choices["exact_codebook"] = ExactExpectationDecision(BookSix(), "target")
    result = {k: bytearray(count) for k in choices}
    for i in range(count):
        hands = deal(6, Random(start+i))
        for key, policy in choices.items():
            if i < audit:
                win, hist = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, hist) > 10) == win
            else:
                win = play(hands, policy, cards_per_turn=1)
            result[key][i] = win
    return result


def run(full=False):
    seeds = (81500000,81600000) if full else (81500000,)
    size = 10000 if full else 120
    old_all=bytearray()
    new_all=bytearray()
    for start in seeds:
        results=cohort(start,size,audit=min(30,size))
        old,new=results["forward"],results["codebook"]
        rescue,regress,diff,half=paired(new,old)
        if full:
            assert (sum(old),sum(new),rescue,regress)==FROZEN[start]
        witness=next((start+i for i,(a,b) in enumerate(zip(new,old))
                      if b and not a),None)
        print("SIX_BOOK",start,size,"forward",sum(old),"book",sum(new),
              "rescue",rescue,"regress",regress,
              "paired_pp",round(diff,4),"95_half_pp",round(half,4),
              "regression",witness,flush=True)
        old_all.extend(old)
        new_all.extend(new)
    print("COMBINED",len(old_all),sum(old_all),sum(new_all),
          paired(new_all,old_all),flush=True)


if __name__=="__main__":
    import sys
    run("--full" in sys.argv)
