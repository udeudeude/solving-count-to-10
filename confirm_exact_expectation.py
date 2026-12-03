"""Frozen skeptical confirmation of exact versus sampled posterior decisions.

The exact no-margin best-response was specified independently of the
margin-selection training stage. These 20,000 deals are new; nothing is
tuned on them. Include the 0.05 threshold candidate as a control.

Run: python -u confirm_exact_expectation.py
"""
from bayesian_endgame import champion, cohort, paired, report
from exact_belief import ExactBeliefDecision
from exact_expectation import ExactExpectationDecision


def run():
    base = champion()
    policies = {
        "old": base,
        "sample16": ExactBeliefDecision(base, "target", 16, "win"),
        "exact_zero": ExactExpectationDecision(base, "target", 0.0),
        "exact_005": ExactExpectationDecision(base, "target", 0.05),
    }
    outcomes=[]
    for start in (81200000, 81300000):
        cohort_results=cohort(start,10000,policies,audit=100)
        report("FROZEN_SKEPTICAL_EXACT",start,cohort_results)
        outcomes.append(cohort_results)
    joint={k:outcomes[0][k]+outcomes[1][k] for k in policies}
    print("COMBINED_STARTS", (81200000,81300000), "N",len(joint["old"]))
    for k in policies:
        print("TOTAL",k,sum(joint[k]),flush=True)
    for k in ("exact_zero","exact_005"):
        for reference in ("old","sample16"):
            print("PAIRED",k,reference,paired(joint[k],joint[reference]),flush=True)
        for start,data in zip((81200000,81300000),outcomes):
            seed=next((start+i for i,(a,b) in enumerate(
                 zip(data[k],data["sample16"])) if not a and b),None)
            print("REGRESSION",k,start,seed,flush=True)
    print("COMPLETE FROZEN EXACT CONFIRMATION",flush=True)


if __name__ == "__main__":
    run()
