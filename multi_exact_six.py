"""Six-player simultaneous Bayesian specialists: legal but strategically non-joint.

At the start of the fourth round each player has exactly two remaining cards.
Preagree that the current target's modulo-six seat AND one publicly selected
second seat may use exact private/public Bayesian expected-outcome choices.
Each specialist models all other fourth-round moves as BookSix. That model is
correct for the original single-specialist champion, but NOT for the two-seat
variant. Thus this is an informative decentralized *independent response*
experiment, NOT a proof that adding a second optimizer improves expectation.

Every action sees only own cards and preceding attributable public plays.
No post-deal communication or real opponent hand is available.
The initial three rounds remain BookSix, so the exact posterior conditions on
the correct earlier strategy. The fully informed hands are only used in the
external experiment / replay auditor.

Exploratory local cohorts: 84500000 (1500), 84600000 (900), 84700000
(1500), 84800000 (1500). 85000000 and 85100000 are reserved as untouched
10,000-deal independent confirmation cohorts for the adjacent two-seat
candidate. Never use these validation seeds for tuning this candidate.
"""
from dataclasses import dataclass
from math import sqrt
from random import Random
from game import deal, play
from evolved_codebook import BookSix
from exact_expectation import ExactExpectationDecision, exact_action_scores
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class IndependentSpecialistsSix:
    """Pre-agreed simultaneous Bayesian optimizers, first plus offset seat.

    If all six seats are specialists, choose seats=6; the action model is
    intentionally approximate for all simultaneous variants with seats>1.
    """
    base: object
    seats: int = 2
    offset: int = 1

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if (len(history) != 3 or len(hand) != 2
                or hand[0] == hand[1] or self.seats == 0):
            return old
        first = (target - 1) % 6
        if self.seats == 1:
            eligible = player == first
        elif self.seats == 2:
            eligible = player in (first, (first + self.offset) % 6)
        elif self.seats == 6:
            eligible = True
        else:
            raise ValueError("seat count must be 0, 1, 2 or 6")
        if not eligible:
            return old
        a, b, norm = exact_action_scores(self.base, hand, target, history, player)
        if norm <= 0:
            raise AssertionError("invalid local posterior normalization")
        score = {hand[0]: a, hand[1]: b}
        if score[hand[0]] > score[old]:
            return hand[0]
        if score[hand[1]] > score[old]:
            return hand[1]
        return old


def paired(new, old):
    """Percentage point gain and paired normal 95% half-width."""
    assert len(new) == len(old) > 1
    n = len(new)
    rescue = sum(bool(a) and not bool(b) for a,b in zip(new,old))
    regress = sum(bool(b) and not bool(a) for a,b in zip(new,old))
    delta = (rescue - regress) / n
    v = ((rescue + regress)/n - delta*delta) * n/(n-1)
    return (rescue, regress, 100*delta, 100*1.96*sqrt(max(v,0)/n))


def cohort(start, n, audit=30, controls=False):
    book = BookSix()
    policies = {
        "single": ExactExpectationDecision(book, "target"),
        "two_adjacent": IndependentSpecialistsSix(book, 2, 1),
    }
    if controls:
        policies["none"] = book
        policies["three_naive"] = IndependentSpecialistsSix(book, 6, 1)
    out = {key: bytearray(n) for key in policies}
    for k in range(n):
        seed = start + k
        hands = deal(6, Random(seed))
        for label, policy in policies.items():
            if k < audit:
                win, trace = play(hands, policy, Random(seed+10000000),
                                  cards_per_turn=1, trace=True)
                assert (independent_replay(hands, trace) > 10) == win
            else:
                win = play(hands, policy, Random(seed+10000000),
                           cards_per_turn=1)
            out[label][k] = win
    return out


def report(start, out):
    base = out["single"]
    for label, wins in out.items():
        if label == "single":
            continue
        resc, lost, gain, half = paired(wins, base)
        seed = next((start+i for i,(a,b) in enumerate(zip(wins,base))
                     if not a and b),None)
        print("SIX_INDEPENDENT_SPECIALISTS",start,"n",len(base),
              "policy",label,"single_wins",sum(base),
              "challenger_wins",sum(wins),
              "rescued",resc,"regressed",lost,
              "gain_pp",round(gain,4),"paired_95_half_pp",round(half,4),
              "first_regression",seed,flush=True)


def run(start=85000000, n=10000):
    if start not in (85000000, 85100000, 84900000):
        raise ValueError("use explicitly declared cohort start")
    out = cohort(start,n,audit=min(35,n),controls=(n<=500))
    report(start,out)
    return out


if __name__ == "__main__":
    import sys
    start = int(sys.argv[1]) if len(sys.argv)>1 else 84900000
    n = int(sys.argv[2]) if len(sys.argv)>2 else 100
    run(start,n)
