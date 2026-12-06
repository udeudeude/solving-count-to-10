"""H149: exact initially random target-rank contention occupancy theorem.

OFFLINE mathematical benchmark, not a strategy: assume every designated
sponsor holding at least one copy of a target plays it, and all other seats
do not. Counts public sponsor coverage only, before strategy-selection
conditioning has biased the remaining locations.
"""
from itertools import combinations
from math import comb
from h134_prefix_ceiling_standard import CUT

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}


def choose(n,k):
    return comb(n,k) if n>=k and k>=0 else 0


def numerator(sizes,sponsors,copies):
    """Number of distinguishable k-position subsets yielding one speaker."""
    if not 1<=copies<=3 or sum(sizes)!=30:
        raise ValueError("rank copies 1..3 and physical 30-card hands required")
    if len(set(sponsors))!=len(sponsors) or any(
            not 0<=i<len(sizes) for i in sponsors):
        raise ValueError("distinct physical sponsor seats required")
    total=sum(sizes[i] for i in sponsors)
    return sum(choose(30-total+sizes[i],copies)-choose(30-total,copies)
               for i in sponsors)


def exact_probability(sizes,sponsors,copies):
    return numerator(sizes,sponsors,copies)/comb(30,copies)


def exhaustive_numerator(sizes,sponsors,copies):
    """Independent slot-by-slot exhaustive proof checker (max 4060 deals)."""
    slots=tuple(j for j,n in enumerate(sizes) for _ in range(n))
    return sum(sum(any(slots[q]==p for q in positions)
                   for p in sponsors)==1
               for positions in combinations(range(30),copies))


def report():
    for players,sizes in SIZES.items():
        for copies in (3,2,1):
            data=[(f,round(exact_probability(sizes,tuple(range(f)),copies)*100,6))
                  for f in range(1,players+1)]
            optimum=max(p for _f,p in data)
            print("H149_THEOREM",players,"copies",copies,
                  "f_percent",data,
                  "max_f",[f for f,p in data if p==optimum])


if __name__=="__main__":
    report()
