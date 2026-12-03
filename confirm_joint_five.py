"""Untouched 20,000-deal confirmation of frozen five-player joint team planning.

The exploratory 941/942/943 cohorts are NOT used here. Target+successor
pair was frozen before this evaluation; the fixed-seat alternative is not
a confirmatory candidate. Two 10,000-deal cohorts are independently seeded.
"""
from math import sqrt
from random import Random
from game import deal, play
from five_exact import FiveExact, five_champion
from joint_five import JointFive
from final_round_reservation import independent_replay


def paired_stats(x,y):
    n=len(x)
    rescued=sum(a and not b for a,b in zip(x,y))
    regressed=sum(b and not a for a,b in zip(x,y))
    effect=(rescued-regressed)/n
    variance=((rescued+regressed)/n-effect*effect)*n/(n-1)
    return (rescued,regressed,round(100*effect,5),
            round(100*1.96*sqrt(variance/n),5))


def main():
    base=five_champion()
    old=FiveExact(base,"target")
    joint=JointFive(base,"target")
    all_old,all_new=bytearray(),bytearray()
    for start in (94800000,94900000):
        a,b=bytearray(),bytearray()
        for i in range(10000):
            seed=start+i
            hands=deal(5,Random(seed))
            if i<100:
                v,h=play(hands,joint,Random(seed+10000000),trace=True)
                assert (independent_replay(hands,h)>10)==v
                w,k=play(hands,old,Random(seed+10000000),trace=True)
                assert (independent_replay(hands,k)>10)==w
                assert h[:4]==k[:4]
            else:
                w=play(hands,old,Random(seed+10000000))
                v=play(hands,joint,Random(seed+10000000))
            a.append(w);b.append(v)
        print("FIVE_JOINT_FROZEN_COHORT",start,
              "N",len(a),"old",sum(a),"joint",sum(b),
              "paired",paired_stats(b,a),
              "regression_seed",next((start+i for i,(w,v) in
                                      enumerate(zip(a,b)) if w and not v),None),
              flush=True)
        all_old.extend(a);all_new.extend(b)
    print("FIVE_JOINT_FROZEN_COMBINED","N",len(all_old),
          "old",sum(all_old),"joint",sum(all_new),
          "paired",paired_stats(all_new,all_old),flush=True)


if __name__=="__main__":
    main()
