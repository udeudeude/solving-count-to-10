"""Independent same-deal test of learned six-player ownership against exact champion.

Exploration used only 81700000..81700099 (100 deals); formal A and B
holdouts are fixed in advance at 81800000 and 81900000, 10000 each.
Policies are frozen before inspecting these untouched data.

Six-player one-card deals only, each player's decisions based solely on
its private cards and previous publicly attributable plays. The posterior
planner enumerates hypothetical allocations and checks prior action
compatibility with the specific opening policy (learned book or former
champion); this model is NOT the real opponents' hidden hands.

Use:
 python -u compare_codebook_exact.py --smoke
 python -u compare_codebook_exact.py --cohort 81800000
 python -u compare_codebook_exact.py --cohort 81900000
"""
from math import sqrt
from random import Random
import sys
from game import deal, play
from exact_expectation import ExactExpectationDecision
from bayesian_endgame import champion as old_champion
from evolved_codebook import BookSix, forward
from final_round_reservation import independent_replay

COHORTS = (81800000, 81900000)
SIZE = 10000


def strategies():
    old = old_champion()
    new = BookSix()
    return {
        "forward_simple": forward(),
        "learned_simple": new,
        "old_exact": ExactExpectationDecision(old, "target"),
        "learned_exact": ExactExpectationDecision(new, "target"),
    }


def paired(challenger, incumbent):
    if len(challenger) != len(incumbent) or len(challenger) < 2:
        raise ValueError("both outcomes must be on the same deals")
    n = len(challenger)
    rescued = sum(a and not b for a, b in zip(challenger, incumbent))
    regressed = sum(b and not a for a, b in zip(challenger, incumbent))
    delta = (rescued - regressed) / n
    variance = ((rescued+regressed)/n - delta*delta)*n/(n-1)
    return rescued, regressed, 100*delta, 100*1.96*sqrt(max(variance,0)/n)


def compare(start, count=SIZE, audit=50):
    policies = strategies()
    outcomes = {key: bytearray(count) for key in policies}
    for k in range(count):
        hands = deal(6, Random(start+k))
        for key, policy in policies.items():
            if k < audit:
                won, hist = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands,hist)>10)==won
            else:
                won = play(hands, policy, cards_per_turn=1)
            outcomes[key][k] = won
    return outcomes


def report(start, out):
    n = len(out["old_exact"])
    print("SIX_CODEBOOK_EXACT", start, "n",n,
          "wins",{name:sum(x) for name,x in out.items()},flush=True)
    old = out["old_exact"]
    for name in ("learned_simple", "learned_exact", "forward_simple"):
        rescue,regress,diff,half = paired(out[name],old)
        regression = next((start+i for i,(a,b) in
                           enumerate(zip(out[name],old)) if not a and b),None)
        print("PAIRED_VS_ESTABLISHED",name,"rescue",rescue,"regress",regress,
              "difference_pp",round(diff,5),
              "95_half_pp",round(half,5),
              "regression_seed",regression,flush=True)
    print("POSTERIOR_ABLATION learned_exact_vs_simple",
          paired(out["learned_exact"],out["learned_simple"]),flush=True)


if __name__ == "__main__":
    if "--smoke" in sys.argv:
        report(81700000,compare(81700000,100,20))
    else:
        idx=sys.argv.index("--cohort") if "--cohort" in sys.argv else None
        if idx is None or idx+1>=len(sys.argv):
            raise SystemExit("Specify --cohort 81800000 or 81900000")
        start=int(sys.argv[idx+1])
        if start not in COHORTS:
            raise SystemExit("unknown precommitted holdout")
        report(start,compare(start))
