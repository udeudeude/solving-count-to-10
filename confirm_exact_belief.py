"""Frozen third/fourth cohorts for six-player exact-posterior specialist.

The candidate (target-index seat, exact public posterior, 16 samples,
win-only objective) was selected before seeds 79200000..79209999 and
79300000..79309999. The simpler approximate-posterior specialist is
included as a paired control; the earlier endgame-parity champion is
the common baseline. Do not tune based on these samples.
"""
from bayesian_endgame import champion, BeliefEndgame, cohort, paired, report
from exact_belief import ExactBeliefDecision


def run():
    base=champion()
    strategies={
        "old":base,
        "approximate_specialist":BeliefEndgame(base,"target",16,"win",True),
        "exact_specialist":ExactBeliefDecision(base,"target",16,"win"),
    }
    cohorts=[]
    for seed in (79200000, 79300000):
        results=cohort(seed,10000,strategies,audit=100)
        report("frozen exact independent confirmation",seed,results)
        cohorts.append(results)
    combined={k:cohorts[0][k]+cohorts[1][k] for k in strategies}
    report("combined frozen exact confirmations",79200000,combined)
    for k in strategies:
        if k=="old":continue
        print("AGAINST_OLD",k, "wins",sum(combined[k]),"of",len(combined[k]),
              "vs_old",sum(combined["old"]),
              "paired",paired(combined[k],combined["old"]),flush=True)
        print("REGRESSION",k,next((seed+i for seed,obs in
              zip((79200000,79300000),cohorts)
              for i,(a,b) in enumerate(zip(obs[k],obs["old"]))
              if not a and b),None),flush=True)
    print("EXACT_VERSUS_APPROXIMATE",
          paired(combined["exact_specialist"],
                 combined["approximate_specialist"]),flush=True)
    print("COMPLETE FROZEN EXACT CONFIRMATION",flush=True)


if __name__=="__main__":
    run()
