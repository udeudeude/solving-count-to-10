"""H522 exact original-deck first-three-rank nominee allocation geometry.

Two independent integer enumerations, one sequential 3-card hypergeometric
process and one labeled-original-deal factorial partition, agree EXACTLY.
No winning-rate claim. Original STANDARD 4/5/6 only.
"""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement,permutations
from math import comb,factorial

HAND_SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
H519_GROUPS={4:((0,),(1,2),(3,)),5:((0,1),(2,3),(4,)),
             6:((0,1),(2,3),(4,5))}
FOUR_OPTIMAL=((0,),(2,3),(1,))

def compositions(total,n):
    if n==1:
        yield (total,)
        return
    for value in range(total+1):
        for others in compositions(total-value,n-1):
            yield (value,)+others

def validate(sizes,groups):
    n=len(sizes)
    if n not in HAND_SIZES or tuple(sizes)!=HAND_SIZES[n]:
        raise ValueError("actual standard original hand sizes only")
    if len(groups)!=3:
        raise ValueError("need first three rank nominee groups")
    flat=[s for g in groups for s in g]
    if len(flat)!=n or sorted(flat)!=list(range(n)):
        raise ValueError("groups must partition all active seats")
    if any(len(g)>2 or not len(g) for g in groups):
        raise ValueError("one or two claimant seats per rank")

def sequential_probability(sizes,groups):
    """Stepwise uniformly allocate physical triplets to remaining seat slots."""
    validate(sizes,groups)
    n=len(sizes)
    dp={tuple(sizes):1}
    triples=tuple(compositions(3,n))
    for group in groups:
        updated=defaultdict(int)
        for rem,weight in dp.items():
            for a in triples:
                if sum(a[seat]>0 for seat in group)!=1:
                    continue
                if any(a[seat]>rem[seat] for seat in range(n)):
                    continue
                w=weight
                for seat in range(n):
                    w*=comb(rem[seat],a[seat])
                nxt=tuple(rem[seat]-a[seat] for seat in range(n))
                updated[nxt]+=w
        dp=dict(updated)
    denom=comb(30,3)*comb(27,3)*comb(24,3)
    return Fraction(sum(dp.values()),denom)

def labelled_partition_probability(sizes,groups):
    """Independent labeled card factorial enumeration, no sequential odds."""
    validate(sizes,groups)
    n=len(sizes)
    def rank_cases(group):
        result=[]
        for triple in combinations_with_replacement(range(n),3):
            c=Counter(triple)
            counts=tuple(c[seat] for seat in range(n))
            if sum(counts[s]>0 for s in group)!=1:
                continue
            ways=factorial(3)
            for v in counts:
                ways//=factorial(v)
            result.append((counts,ways))
        return result
    choices=[rank_cases(group) for group in groups]
    favorable=0
    for a,wa in choices[0]:
        for b,wb in choices[1]:
            for c,wc in choices[2]:
                rem=tuple(sizes[s]-a[s]-b[s]-c[s] for s in range(n))
                if min(rem)<0:
                    continue
                high_den=1
                for v in rem:
                    high_den*=factorial(v)
                favorable+=wa*wb*wc*(factorial(21)//high_den)
    all_den=1
    for h in sizes:all_den*=factorial(h)
    all_original=factorial(30)//all_den
    return Fraction(favorable,all_original)

def four_chart_atlas():
    sizes=HAND_SIZES[4]
    atlas={}
    for perm in permutations(range(4)):
        groups=((perm[0],),tuple(sorted(perm[1:3])),(perm[3],))
        atlas[groups]=sequential_probability(sizes,groups)
    assert len(atlas)==12
    return atlas

def forced_filler_probability(players):
    """Event any seat entirely owns ranks 1..3 (9 physical low cards).

    Such events are disjoint: any two whole hands exceed 9 cards together.
    """
    if players not in HAND_SIZES:
        raise ValueError("original 4/5/6 standard only")
    sizes=HAND_SIZES[players]
    assert 2*min(sizes)>9
    return sum((Fraction(comb(9,h),comb(30,h)) for h in sizes),Fraction())

def verified_report():
    reports={}
    for n in HAND_SIZES:
        g=H519_GROUPS[n]
        p=sequential_probability(HAND_SIZES[n],g)
        assert p==labelled_partition_probability(HAND_SIZES[n],g)
        e=forced_filler_probability(n)
        reports[n]={"h519_group":g,
                    "exact_nominee_only_through3":str(p),
                    "nominee_only_prob":float(p),
                    "forced_low_filler_bound":str(e),
                    "forced_low_filler_bound_prob":float(e),
                    "actual_opening_true_prob_min":float(max(Fraction(),p-e)),
                    "actual_opening_true_prob_max":float(min(Fraction(1),p+e))}
    atlas=four_chart_atlas()
    best=max(atlas.values())
    worst=min(atlas.values())
    assert atlas[FOUR_OPTIMAL]==best
    reports["four_exact_chart_atlas"]={
        "charts":len(atlas),"best_probability":str(best),
        "best_roles":[str(g) for g,p in atlas.items() if p==best],
        "worst_probability":str(worst),
        "frozen_h519_chart_probability":str(atlas[H519_GROUPS[4]]),
        "best_minus_frozen":str(best-atlas[H519_GROUPS[4]])}
    return reports

if __name__=="__main__":
    import json
    print("H522_EXACT_PASS "+json.dumps({str(k): v for k, v in verified_report().items()},sort_keys=True))
