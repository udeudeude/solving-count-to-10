"""H550: exact public-action information atlas for original 4/5/6 charter.

Finite combinatorial enumeration of a single seat's rank-multiset marginal in
the true 30-card physical deck. This describes an OPENING information channel,
not the joint public six-seat posterior and NOT a strategy winning result.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from math import comb, log2

from h543_four_rank_mask_trial import role_pick, BEST, RISK

@lru_cache(maxsize=None)
def hand_multisets(total, ranks=10):
    """All rank multiplicities with three copies per rank."""
    if ranks==0:
        return ((),) if total==0 else ()
    return tuple((c,)+tail
                 for c in range(min(3,total)+1)
                 for tail in hand_multisets(total-c,ranks-1))

def entropy(masses):
    total=sum(masses)
    if not total:return 0.
    return -sum((v/total)*log2(v/total) for v in masses if v)

def seat_size(n,seat):
    return (8 if seat<2 else 7) if n==4 else 30//n

def seat_information(n,seat,mask):
    assert n in (4,5,6) and 0<=seat<n and 0<=mask<1<<n
    size=seat_size(n,seat)
    joint=[Counter() for _ in range(4)]
    played=Counter()
    total=0
    for counts in hand_multisets(size):
        w=1
        for count in counts:
            w*=comb(3,count)
        hand=tuple(v for v,c in enumerate(counts,1) for _ in range(c))
        action=role_pick(hand,seat,n,mask)
        played[action]+=w
        for r in range(1,5):
            retained=int(counts[r-1] - int(action==r) > 0)
            joint[r-1][(action,retained)]+=w
        total+=w
    assert total==comb(30,size), (n,seat,total,comb(30,size))
    output={}
    for r in range(1,5):
        j=joint[r-1]
        remain=sum(w for (action,x),w in j.items() if x)
        marginal=(total-remain,remain)
        h=entropy(marginal)
        conditional=0.
        for a, count_a in played.items():
            conditional+=(count_a/total)*entropy((j[(a,0)],j[(a,1)]))
        mi=h-conditional
        assert -1e-10<=mi<=h+1e-10
        output[str(r)]={"prob_retained":remain/total,
                        "prior_entropy_bits":h,
                        "conditional_entropy_bits":conditional,
                        "mutual_information_bits":mi}
    return {"seat":seat,"cards":size,"physical_weight":total,
            "prob_plays_rank4":played[4]/total,
            "rank_information":output}

def atlas():
    result={}
    for n in (4,5,6):
        result[str(n)]={}
        for label,mask in (("risk",RISK[n]),("throughput",BEST[n])):
            seats=[seat_information(n,seat,mask) for seat in range(n)]
            result[str(n)][label]={"mask":mask,"seats":seats,
                "mean_rank4_mutual_information_bits":sum(s["rank_information"]["4"]["mutual_information_bits"] for s in seats)/n,
                "mean_rank4_retained_probability":sum(s["rank_information"]["4"]["prob_retained"] for s in seats)/n,
                "mean_rank4_prior_entropy_bits":sum(s["rank_information"]["4"]["prior_entropy_bits"] for s in seats)/n,
                "mean_rank4_conditional_entropy_bits":sum(s["rank_information"]["4"]["conditional_entropy_bits"] for s in seats)/n,
                "mean_rank4_play_probability":sum(s["prob_plays_rank4"] for s in seats)/n}
        if n==4:
            assert result[str(n)]["risk"] == result[str(n)]["throughput"]
    return {"experiment":"H550","mathematical_scope":"exact physical single-seat marginal",
            "not_joint_information":True,
            "not_full_game":True,
            "not_a_winning_rate":True,
            "data":result}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--compact",action="store_true")
    args=parser.parse_args()
    a=atlas()
    if args.compact:
        a["data"]={n:{k:{kk:vv for kk,vv in value.items() if kk!="seats"}
                      for k,value in variants.items()} for n,variants in a["data"].items()}
    print("H550_EXACT_INFORMATION",json.dumps(a,sort_keys=True),flush=True)
