"""Paired Rao-Blackwellized opening comparisons for six-player STANDARD.

Each opening's first-three-round public trace induces its own exact physical
posterior. Instead of sampling the fourth/fifth-round eventual 0/1 outcome,
integrate winning mass over ALL matching hidden allocations for that opening.
By the tower property, this conditional expectation has the same population
mean as actual play with the publicly coordinated two-seat plan. Crucially,
the two openings need not induce the SAME public state, only each posterior
must be conditioned on the deterministic opening that produced its state.

Also measure posterior support reduction as a descriptive information
metric, NOT a causal proof that information caused any win-rate difference.
"""
from math import sqrt, log2
from random import Random
import sys
from evolved_codebook import BookSix
from rebalanced_six import RebalancedSix
from game import deal,play
from joint_six import public_team_plan
from final_round_reservation import independent_replay

PHYSICAL_PRIOR=7484400

def conditional(base, hands, seed, audit=False):
    won, trace=play(hands,base,Random(seed+10000000),
                    trace=True,cards_per_turn=1)
    if audit:
        assert (independent_replay(hands,trace)>10)==won
        assert all(len(moves)==6 for _,moves,_ in trace)
    if len(trace)<3 or trace[2][2]>10:
        return 1.0,None
    _,_,diag=public_team_plan(trace[:3],"fixed",base)
    initial,single,joint,mass,_=diag
    if mass==0:
        return 0.0,None
    assert 0<=initial<=single<=joint<=mass<=PHYSICAL_PRIOR
    return joint/mass, log2(PHYSICAL_PRIOR/mass)

def cohort(start,n):
    a,b=BookSix(),RebalancedSix()
    differences=[]
    book_rates=[]; rebalanced_rates=[]
    bits_differences=[]
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        x,info_x=conditional(a,hands,seed,i<60)
        y,info_y=conditional(b,hands,seed,i<60)
        book_rates.append(x)
        rebalanced_rates.append(y)
        differences.append(y-x)
        if info_x is not None and info_y is not None:
            bits_differences.append(info_y-info_x)
        if (i+1)%500==0:
            print("CONDITIONAL_PROGRESS",start,i+1,
                  "book",round(sum(book_rates)/(i+1),6),
                  "rebalanced",round(sum(rebalanced_rates)/(i+1),6),
                  flush=True)
    mean=sum(differences)/n
    variance=sum((x-mean)**2 for x in differences)/(n-1)
    print("CROSS_OPENING_EXACT",start,n,
          "book_joint_expected_rate",round(sum(book_rates)/n,7),
          "rebalanced_joint_expected_rate",round(sum(rebalanced_rates)/n,7),
          "reb_minus_book_pp",round(100*mean,6),
          "95_half_pp",round(196*sqrt(variance/n),6),
          flush=True)
    m=len(bits_differences)
    if m>1:
        info_mean=sum(bits_differences)/m
        var=sum((x-info_mean)**2 for x in bits_differences)/(m-1)
        print("CROSS_OPENING_SUPPORT_INFORMATION",start,
              "paired_nonterminal_states",m,
              "reb_minus_book_bits",round(info_mean,6),
              "95_half_bits",round(1.96*sqrt(var/m),6),
              "interpretation","conditional-support reduction, not mutual information",
              flush=True)

if __name__=="__main__":
    cohort(int(sys.argv[1]),int(sys.argv[2]))
