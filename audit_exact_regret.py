"""Six-player conditional Bayes-regret diagnostic, on previously unseen deals.

At round four, how often does exact inference actually change the optimal
choice, and how much conditional win probability does 16-sample planning
leave on the table? This is an *auditor* permitted to inspect actual hands
to reconstruct the focal player's own remaining cards only. No policy is
given any other player's hidden hand.

Run: python -u audit_exact_regret.py
"""
from collections import Counter
from math import sqrt
from random import Random
from game import deal, play
from bayesian_endgame import champion
from exact_belief import ExactBeliefDecision
from exact_expectation import exact_action_scores
from final_round_reservation import independent_replay


def run(start=81500000, count=5000):
    base=champion()
    samples=ExactBeliefDecision(base,"target",16,"win")
    stats=Counter()
    regrets=[]
    improvements=[]
    examples={}
    for seed in range(start,start+count):
        hands=deal(6,Random(seed))
        won,hist=play(hands,base,Random(seed+10000000),trace=True)
        if seed-start<40:
            assert (independent_replay(hands,hist)>10)==won
        if len(hist)<4:
            stats["early_win"]+=1
            regrets.append(0.0)
            improvements.append(0.0)
            continue
        h=hist[:3]
        t=h[-1][2]
        player=(t-1)%6
        my=list(hands[player])
        for _,moves,_ in h:
            for p,v in moves:
                if p==player:
                    my.remove(v)
        if my[0]==my[1]:
            stats["duplicate_hand"]+=1
            regrets.append(0.0)
            improvements.append(0.0)
            continue
        a,b,total=exact_action_scores(base,my,t,h,player)
        stats["evaluated"]+=1
        old=base(my,t,h,player,Random(0))
        sample=samples(my,t,h,player,Random(0))
        scores={my[0]:a,my[1]:b}
        best=max(a,b)
        if a==b:
            stats["tie"]+=1
        if best==0:
            stats["both_zero"]+=1
        elif a==b:
            stats["positive_tie"]+=1
        else:
            stats["meaningful_choice"]+=1
        if sample!=old:
            stats["sample_changed"]+=1
        if scores[sample]<best:
            stats["sample_suboptimal"]+=1
            examples.setdefault("sample_suboptimal",(seed,t,player,my,a,b,total,
                                                      old,sample))
        if scores[old]<best:
            stats["base_suboptimal"]+=1
            examples.setdefault("base_suboptimal",(seed,t,player,my,a,b,total,
                                                    old,sample))
        if scores[sample]<scores[old]:
            stats["sample_worse_than_base"]+=1
        regrets.append((best-scores[sample])/total)
        improvements.append((best-scores[old])/total)

    def summarize(values):
        n=len(values)
        avg=sum(values)/n
        sd=sqrt(max(0.0,sum((x-avg)**2 for x in values)/(n-1)))
        return (round(100*avg,5),round(100*1.96*sd/sqrt(n),5))
    print("BAYES_REGRET",start,count,dict(sorted(stats.items())),flush=True)
    print("EXACT_VS_SAMPLE_EXPECTED_WIN_GAIN_PP_AND_95HALF",
          summarize(regrets),flush=True)
    print("EXACT_VS_BASE_EXPECTED_WIN_GAIN_PP_AND_95HALF",
          summarize(improvements),flush=True)
    print("EXAMPLES",examples,flush=True)
    print("COMPLETE BAYES REGRET AUDIT",flush=True)


if __name__=="__main__":
    run()
