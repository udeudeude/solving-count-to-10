"""H632 exact rank1 PUBLIC ATTRIBUTABLE INFORMATION vs resource use.

Original SIX one-card STANDARD and true 30 physical cards, 3 rank1 copies.
A: singleton rank1 nominee {0}, B: nominees {0,3}; all 2/3-copy private
holders claim one rank1.  Information is for public *rank1 claimant seat
subset only*, not full attributable cards or complete-game win probability.
"""
from itertools import combinations,product
from collections import Counter
from math import comb,prod,log2
import json

SIZES=(5,)*6
DEN=comb(30,3)
ROLES={"one":frozenset({0}),"two":frozenset({0,3})}

def observed(counts,nominees):
    return tuple(i for i,m in enumerate(counts)
                 if m>=2 or (m==1 and i in nominees))

def profiles_by_slots():
    """Independently enumerate all 4060 labeled original rank1 positions."""
    positions=tuple(i for i,h in enumerate(SIZES) for _ in range(h))
    assert len(positions)==30
    return [(tuple(sum(positions[k]==seat for k in triple)
                    for seat in range(6)),1)
            for triple in combinations(range(30),3)]

def profiles_by_weight():
    """Independent multivariate hypergeometric occupancy enumeration."""
    p=[(c,prod(comb(h,x) for h,x in zip(SIZES,c)))
       for c in product(range(4),repeat=6) if sum(c)==3]
    assert sum(w for _c,w in p)==DEN
    return p

def entropy(weights):
    total=sum(weights)
    assert total>0
    return -sum((w/total)*log2(w/total) for w in weights if w)

def info(profiles,nominees):
    pub=Counter()
    per_seat=[Counter() for _ in SIZES]
    local_counts=[Counter() for _ in SIZES]
    mass=0
    spent=0
    unique=0
    for counts,weight in profiles:
        claimant=observed(counts,nominees)
        pub[claimant]+=weight
        mass+=weight
        spent+=weight*len(claimant)
        unique+=weight*(len(claimant)==1)
        for seat in range(6):
            per_seat[seat][(counts[seat],claimant)]+=weight
            local_counts[seat][counts[seat]]+=weight
    assert mass==DEN
    conditional=[]
    for seat in range(6):
        score=0.0
        for m,frequency in local_counts[seat].items():
            score+=(frequency/DEN)*entropy(
                [w for (k,y),w in per_seat[seat].items() if k==m])
        conditional.append(score)
    return dict(rank1_claims_histogram=dict(Counter({str(len(y)):sum(v for yy,v in pub.items() if len(yy)==len(y))
                                     for y in pub})),
                exact_unique=unique,
                exact_total_rank1_cards_spent=spent,
                mean_rank1_cards_spent=spent/DEN,
                number_public_rank1_seat_patterns=len(pub),
                public_claimant_set_entropy_bits=entropy(pub.values()),
                mutual_information_about_opponent_rank1_ownership_bits_per_seat=conditional,
                mean_conditional_opponent_information_bits=sum(conditional)/6)

def run():
    a={key:info(profiles_by_slots(),role)
       for key,role in ROLES.items()}
    b={key:info(profiles_by_weight(),role)
       for key,role in ROLES.items()}
    for role in ROLES:
        left,right=a[role],b[role]
        for key in left:
            if isinstance(left[key],float):
                assert abs(left[key]-right[key])<1e-12,(role,key)
            elif isinstance(left[key],list):
                assert all(abs(x-y)<1e-12 for x,y in zip(left[key],right[key]))
            else:assert left[key]==right[key],(role,key)
        assert left["exact_unique"]==2560
    assert a["one"]["exact_total_rank1_cards_spent"]==3060
    assert a["two"]["exact_total_rank1_cards_spent"]==4560
    result=dict(study="H632",players=6,original_physical_rank1_slots=DEN,
                nominee_roles={key:sorted(s) for key,s in ROLES.items()},
                data=a,mean_conditional_information_gain_bits=
                    a["two"]["mean_conditional_opponent_information_bits"]-
                    a["one"]["mean_conditional_opponent_information_bits"],
                claimant_subset_entropy_gain_bits=
                    a["two"]["public_claimant_set_entropy_bits"]-
                    a["one"]["public_claimant_set_entropy_bits"],
                expected_additional_rank1_cards_spent=
                    (4560-3060)/DEN,
                source_methods_agree=True,
                caveat="Information ONLY in rank1 claiming seat set, not fillers or downstream entire game.")
    print("H632_EXACT",json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":run()
