"""H345: exact first-reveal rank-1 election restricted to own rank-1 multiplicity.

This is an original-deck first-round theorem for 4/5/6 one-card STANDARD,
NOT an end-to-end game-win claim or a generally optimal private-hand policy.
Rules: public predeal seat identities and own copy count m of rank 1 only.
Each seat plays 1 iff its immutable own m-dependent binary prescription says
so. Other ranks are legal fillers since every initial hand has >=5 cards.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
import json

CAPS = {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
DENOM = comb(30,3)


def occupancy_profiles(sizes):
    """Closed-form counts of three identical rank-1 cards among 30 slots."""
    n=len(sizes)
    for i in range(n):
        v=[0]*n
        v[i]=3
        yield tuple(v),comb(sizes[i],3)
    for i in range(n):
        for j in range(n):
            if i==j:continue
            v=[0]*n
            v[i],v[j]=2,1
            yield tuple(v),comb(sizes[i],2)*sizes[j]
    for indices in combinations(range(n),3):
        v=[0]*n
        for i in indices:v[i]=1
        yield tuple(v),sizes[indices[0]]*sizes[indices[1]]*sizes[indices[2]]


def physical_slot_profiles(sizes):
    """Independent literal enumeration of all C(30,3)=4,060 rank placements."""
    positions=tuple(i for i,size in enumerate(sizes) for _ in range(size))
    assert len(positions)==30
    result=Counter()
    for a,b,c in combinations(range(30),3):
        counts=[0]*len(sizes)
        counts[positions[a]]+=1
        counts[positions[b]]+=1
        counts[positions[c]]+=1
        result[tuple(counts)]+=1
    assert sum(result.values())==DENOM
    return result


def evaluate(sizes,singles,doubles,triples=None,profiles=None):
    """Exact success and collision weights, no statistical approximations."""
    n=len(sizes)
    if triples is None:triples=(1,)*n
    if profiles is None:profiles=dict(occupancy_profiles(sizes))
    assert len(singles)==len(doubles)==len(triples)==n
    successes=collisions=zero=0
    for occupancy,weight in profiles.items():
        claims=sum(
            (triples[i] if m==3 else doubles[i] if m==2 else singles[i] if m==1 else 0)
            for i,m in enumerate(occupancy))
        if claims==1:successes+=weight
        elif claims>1:collisions+=weight
        else:zero+=weight
    assert successes+collisions+zero==DENOM
    return successes,collisions,zero


def optimal_doubles(sizes,singles):
    """Exact conditional minimization: 2-copy owner should claim iff the
    other singleton holder is likelier to abstain than claim.
    Tie: claim, preserving a target opportunity rather than spending a
    non-target card. This tie choice cannot change first-count success.
    """
    n=len(sizes)
    b=[]
    for i in range(n):
        abstain=sum(sizes[j] for j in range(n) if j!=i and not singles[j])
        claim=sum(sizes[j] for j in range(n) if j!=i and singles[j])
        b.append(int(abstain>=claim))
    return tuple(b)


def exact_optimum(players):
    sizes=CAPS[players]
    n=len(sizes)
    symbolic=dict(occupancy_profiles(sizes))
    assert sum(symbolic.values())==DENOM
    physical=physical_slot_profiles(sizes)
    assert physical==symbolic
    best=-1
    maximizers=[]
    all_singles=[]
    for singles in product((0,1),repeat=n):
        doubles=optimal_doubles(sizes,singles)
        score=evaluate(sizes,singles,doubles,profiles=symbolic)[0]
        all_singles.append((singles,doubles,score))
        if score>best:
            best=score
            maximizers=[(singles,doubles)]
        elif score==best:
            maximizers.append((singles,doubles))
    # Independent 2^(2n) exhaustive action-table search, without using
    # the optimal_doubles analytic threshold.
    brute_best=-1
    brute_arg=[]
    for singles in product((0,1),repeat=n):
        for doubles in product((0,1),repeat=n):
            s=evaluate(sizes,singles,doubles,profiles=physical)[0]
            if s>brute_best:
                brute_best=s
                brute_arg=[(singles,doubles)]
            elif s==brute_best:
                brute_arg.append((singles,doubles))
    assert best==brute_best
    assert all((a,b) in brute_arg for a,b in maximizers)
    # Distinguished unique-nominee solution; if multiple choices attain
    # the same maximum, break ties by minimizing rank-1 collisions.
    one_nominee=[(a,b) for a,b in maximizers if sum(a)==1]
    candidate=min(one_nominee or maximizers,
                  key=lambda ab:(evaluate(sizes,*ab,profiles=symbolic)[1],
                                 tuple(-v for v in ab[0])))
    singles,doubles=candidate
    success,collision,zero=evaluate(sizes,singles,doubles,profiles=physical)
    triple=sum(comb(size,3) for size in sizes)
    majority=triple+sum(comb(sizes[i],2)*sizes[j]
                        for i in range(n) for j in range(n) if i!=j)
    # Collision-free nominee + private monopoly, from H344.
    safe=max(
        evaluate(sizes,tuple(int(i==nominee) for i in range(n)),
                 tuple(int(i==nominee) for i in range(n)),
                 profiles=physical)[0] for nominee in range(n))
    assert best==success and collision>=0 and safe<best
    result={
        "players":players,"capacities":sizes,"physical_rank_copy_placements":DENOM,
        "best_single_round_rank1_count":best,
        "probability_exact":str(Fraction(best,DENOM)),
        "best_count_per_4060":best,
        "maximizing_occupancy_policies":len(maximizers),
        "sample_optimal_singles":singles,"sample_optimal_doubles":doubles,
        "sample_optimal_triples":(1,)*n,
        "candidate_collisions":collision,
        "candidate_zero_claims":zero,
        "safe_nominee_plus_monopoly":safe,
        "two_copy_majority_safe":majority,
        "immediate_gain_vs_collision_free_nominee":best-safe,
        "scope":"First simultaneous play only; local rank-1 occupancy rules only; not complete-game wins",
        "independent_methods":["symbolic 3-copy allocations and conditional thresholds",
                               "all 4060 physical slot placements; all 2^(2n) action tables"],
    }
    return result


def run():
    outcomes={}
    for players in CAPS:
        r=exact_optimum(players)
        outcomes[players]=r
        print("H345_EXACT",json.dumps(r,sort_keys=True),flush=True)
    assert [outcomes[n]["best_count_per_4060"] for n in (4,5,6)]==[
        3108,2836,2560]
    assert [outcomes[n]["safe_nominee_plus_monopoly"] for n in (4,5,6)]==[
        2646,2116,1810]
    return outcomes


if __name__=="__main__":
    run()
