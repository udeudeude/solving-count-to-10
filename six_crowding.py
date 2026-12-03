"""Six-player simultaneous best response crowding/advance diagnostic.

This is an external paired-deal mechanism audit, not a new playable rule.
It tests the counterintuitive hypothesis that recruiting every player as an
independent Bayesian optimizer may make the team WORSE than using one or two.

Each policy uses the same BookSix() first three rounds, private own hands,
and public attributable history. The auditor alone reads finished traces.
In the fourth round, record target collisions, stalls, and count advances.
Frozen *exploratory*, NOT independent championship, cohort 86400000/1400.
"""
from collections import Counter
from random import Random
from evolved_codebook import BookSix
from exact_expectation import ExactExpectationDecision
from multi_exact_six import IndependentSpecialistsSix, paired
from game import deal, play


def cohort(start=86400000,n=1400):
    base=BookSix()
    policies={
        "one":ExactExpectationDecision(base,"target"),
        "two":IndependentSpecialistsSix(base,2,1),
        "all_six":IndependentSpecialistsSix(base,6),
    }
    stats={name:Counter() for name in policies}
    outcomes={name:bytearray(n) for name in policies}
    for index,seed in enumerate(range(start,start+n)):
        hands=deal(6,Random(seed))
        for name,policy in policies.items():
            won,hist=play(hands,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            s=stats[name]
            outcomes[name][index]=won
            s["deals"]+=1
            s["wins"]+=won
            if len(hist)>=4:
                target,moves,after=hist[3]
                counts=Counter(v for _,v in moves)
                s["fourth_rounds"]+=1
                s["target_collisions"]+=int(counts[target]>1)
                s["stalls"]+=int(after==target)
                s["advance_sum"]+=after-target
    for name,s in stats.items():
        m=s["fourth_rounds"]
        print("SIX_CROWDING",start,n,name,"wins",s["wins"],
              "fourth_rounds",m,
              "target_collisions",s["target_collisions"],
              "stalls",s["stalls"],
              "advance_sum",s["advance_sum"],
              "mean_advance",round(s["advance_sum"]/m,6),flush=True)
    for candidate,control in (("two","one"),("all_six","one"),
                              ("all_six","two")):
        resc,lost,diff,half=paired(outcomes[candidate],outcomes[control])
        regression=next((start+i for i,(a,b) in enumerate(
            zip(outcomes[candidate],outcomes[control])) if not a and b),None)
        print("SIX_CROWDING_PAIRED",start,n,
              "candidate",candidate,"control",control,
              "rescued",resc,"regressed",lost,
              "delta_pp",round(diff,4),"paired_95_half_pp",round(half,4),
              "first_regression",regression,flush=True)
    return stats


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 86400000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 1400
    cohort(start,n)
