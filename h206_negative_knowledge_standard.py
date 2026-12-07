"""H206: decode the missing rank-one seat, not merely ANY owner.

Frozen predeal H203 score table, NEW disjoint FIVE/SIX validation cohorts.
Private rank-one identity is available ONLY to this external auditor; live
first-round behavior uses the old legal original-game H186 charter.
"""
import argparse
from collections import Counter
from math import comb, exp, lgamma, log, log2, sqrt
from random import Random
from statistics import NormalDist

from game import deal,play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter,SIZES,CHARTERS
from h203_passive_collateral_standard import (
    outside,predeal_model,public_first_round,zero_claim_world,
    TRAIN_START,TRAIN_COUNT,VALIDATION_STARTS,PHYSICAL_STARTS,
)

SEEDS={
    5:(1211500000,1212500000),
    6:(1211600000,1212600000),
}
COUNT=40000
MODES=("fixed","lowest_rank","trained_absent","wrong_way_holder")


def _public_predictions(players,moves,model):
    candidate=outside(players)
    scores=dict(moves)
    return {
        "fixed":candidate[0],
        "lowest_rank":min(candidate,key=lambda s:(scores[s],s)),
        "trained_absent":min(candidate,key=lambda s:(model[(s,scores[s])],s)),
        "wrong_way_holder":max(candidate,key=lambda s:(model[(s,scores[s])],-s)),
    }


def numerical_exact_p(rescues,losses):
    """Evaluates the EXACT discordant-binomial tail in stable floating point."""
    n=rescues+losses
    if n==0:return 1.0
    small=min(rescues,losses)
    logs=[lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)-n*log(2)
          for k in range(small+1)]
    m=max(logs)
    return min(1.,2*exp(m)*sum(exp(v-m) for v in logs))


def fano_bits(error):
    """Four equiprobable seat classes, one estimate made from public record."""
    if not 0<=error<=0.75:
        raise ValueError("Fano error upper bound must be <= random-class error")
    h=0 if error in (0,1) else -error*log2(error)-(1-error)*log2(1-error)
    return max(0.,2-h-error*log2(3))


def upper_error_wilson(errors,n):
    """97.5%-one-sided Wilson, Bonferroni for the two player counts."""
    if not 0<=errors<=n or n==0:raise ValueError("valid conditional trials")
    p=errors/n
    z=NormalDist().inv_cdf(.975)
    z2=z*z
    return (p+z2/(2*n)+z*sqrt(p*(1-p)/n+z2/(4*n*n)))/(1+z2/n)


def four_control(n=1500,seed=1211400000):
    ref=CountCertificateCharter(4,"count_rotate_certificate")
    zeros=0
    for k in range(n):
        hands=deal(4,Random(seed+k))
        assert tuple(map(len,hands))==SIZES[4]==(8,8,7,7)
        first=public_first_round(hands,ref)
        if zero_claim_world(hands,first,4):
            zeros+=1
            assert all(1 in hands[s] for s in outside(4))
            assert all(1 not in hands[s] for s in CHARTERS[4])
    print("H206_FOUR_NO_ABSENT_SEAT",n,"zero_worlds",zeros,flush=True)
    assert zeros>0
    return zeros


def cohort(players,start,n=COUNT):
    if players not in SEEDS or start not in SEEDS[players] or n<2:
        raise ValueError("frozen new FIVE/SIX independent blocks")
    for old_start in (TRAIN_START[players],)+VALIDATION_STARTS[players]+PHYSICAL_STARTS[players]:
        assert set(range(start,start+n)).isdisjoint(range(old_start,old_start+40000))
    base=CountCertificateCharter(players,"count_rotate_certificate")
    model=predeal_model(players)
    acc=Counter()
    pairs=Counter()
    witnesses={}
    for offset in range(n):
        seed=start+offset
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        moves=public_first_round(hands,base)
        if not zero_claim_world(hands,moves,players):
            continue
        missing=[s for s in outside(players) if hands[s].count(1)==0]
        assert len(missing)==1
        true=missing[0]
        acc["zero_worlds"]+=1
        acc[("true_seat",true)]+=1
        guessed=_public_predictions(players,moves,model)
        hits={mode:int(seat==true) for mode,seat in guessed.items()}
        for mode in MODES:
            acc[(mode,"correct")]+=hits[mode]
            acc[(mode,"confusion",true,guessed[mode])]+=1
        for challenger,control in (
            ("trained_absent","fixed"),
            ("lowest_rank","fixed"),
            ("trained_absent","lowest_rank"),
            ("wrong_way_holder","fixed"),
        ):
            d=hits[challenger]-hits[control]
            if d>0:
                pairs[(challenger,control,"rescues")]+=1
                witnesses.setdefault((challenger,control,"rescue"),seed)
            if d<0:
                pairs[(challenger,control,"regressions")]+=1
                witnesses.setdefault((challenger,control,"regression"),seed)
        if offset<8:
            # This is an independently replayable source-game action.
            won,hist=play(hands,base,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            assert hist[0][1]==moves
            assert (independent_replay(hands,hist)>10)==won
    z=acc["zero_worlds"]
    assert z>0
    summary={mode:{"correct":acc[(mode,"correct")],
                   "accuracy_pct":100*acc[(mode,"correct")]/z}
             for mode in MODES}
    err=z-acc[("trained_absent","correct")]
    upper=upper_error_wilson(err,z)
    lower=fano_bits(upper) if upper<=0.75 else 0.
    print("H206_COMPLETE",players,start,n,"zero_worlds",z,
          "missing_seat_counts",{s:acc[("true_seat",s)] for s in outside(players)},
          "accuracies",summary,"trained_error",err/z,
          "fano_empirical_bits",fano_bits(err/z) if err/z<=0.75 else 0.,
          "error_upper_bonferroni_wilson",upper,
          "fano_conservative_bits",lower,
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    for challenger,control in (
        ("trained_absent","fixed"),
        ("lowest_rank","fixed"),
        ("trained_absent","lowest_rank"),
        ("wrong_way_holder","fixed"),
    ):
        r=pairs[(challenger,control,"rescues")]
        l=pairs[(challenger,control,"regressions")]
        print("H206_PAIRED",players,start,challenger,"vs",control,
              "rescues",r,"regressions",l,
              "delta_pp",100*(r-l)/z,
              "numerically_exact_p",numerical_exact_p(r,l),flush=True)
    return acc,pairs


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int,nargs="?")
    ap.add_argument("--count",type=int,default=COUNT)
    a=ap.parse_args()
    if a.players==4:four_control()
    else:cohort(a.players,a.start,a.count)
