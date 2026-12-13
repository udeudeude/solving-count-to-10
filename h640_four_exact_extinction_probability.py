"""H640 exact ORIGINAL FOUR first-row future-rank death probability.

Rank-by-rank integer dynamic programming counts assignments of rank labels
to 30 distinguishable initial seat slots, respecting 8/8/7/7 capacities.
Each allocation of 3 identical rank labels across seats has weight
product_s C(remaining slots in seat s, allocations_s).
All 28 (rank, triple-seat) death events are pairwise disjoint because
a FOUR first row has only four cards. There is NO Monte Carlo here.
"""
from functools import lru_cache
from itertools import combinations
from math import comb,factorial
import json
from h637_tiered_filler_information import CHART
from h637_original_slot_weights import SIZES
from h639_four_exact_rank_death import TRIPLES,exact_witness

CAPS=SIZES[4]
DEN=factorial(30)//factorial(3)**10

def pattern_weight(rank,seats,mode):
    if not (4<=rank<=10 and len(seats)==3 and len(set(seats))==3
            and all(s in range(4) for s in seats)):
        raise ValueError('physical FOUR target pattern required')
    if mode not in ('low','high','alternating'):
        raise ValueError('first-row charter')
    included=set(seats)
    allowed=[]
    for r in range(1,11):
        options=[]
        for x in TRIPLES:
            if r==rank and any(x[s]!=int(s in included) for s in range(4)):
                continue
            good=True
            for s in included:
                if r<=3:
                    if s in CHART[4][r-1] and x[s]:good=False
                    if s not in CHART[4][r-1] and x[s]>=2:good=False
                elif r!=rank:
                    small=(mode=='low' or mode=='alternating' and s%2==0)
                    if small and r<rank and x[s]:good=False
                    if not small and r>rank and x[s]:good=False
            if good:options.append(x)
        allowed.append(tuple(options))
    @lru_cache(None)
    def dp(r,left):
        if r==10:
            return int(not any(left))
        result=0
        for x in allowed[r]:
            if any(x[s]>left[s] for s in range(4)):continue
            choices=1
            for s in range(4):choices*=comb(left[s],x[s])
            result+=choices*dp(r+1,tuple(left[s]-x[s] for s in range(4)))
        return result
    return dp(0,CAPS)

@lru_cache(None)
def all_original_labelings():
    """Independent normalization control, same weighted combinatorial slot law."""
    @lru_cache(None)
    def go(rank,left):
        if rank==10:return int(not any(left))
        return sum((comb(left[0],x[0])*comb(left[1],x[1])*
                    comb(left[2],x[2])*comb(left[3],x[3]))*
                   go(rank+1,tuple(left[s]-x[s] for s in range(4)))
                   for x in TRIPLES if all(x[s]<=left[s] for s in range(4)))
    return go(0,CAPS)

def analyze():
    assert all_original_labelings()==DEN
    result={}
    for mode in ('low','high','alternating'):
        cells=[]
        for r in range(4,11):
            for seats in combinations(range(4),3):
                numerator=pattern_weight(r,seats,mode)
                assert bool(numerator)==bool(exact_witness(r,seats,mode))
                if numerator:
                    cells.append({'rank':r,'seats':seats,'numerator':numerator})
        total=sum(c['numerator'] for c in cells)
        result[mode]={'numerator':total,'denominator':DEN,
                      'probability':total/DEN,
                      'expected_out_of_24000':24000*total/DEN,
                      'feasible_patterns':len(cells),
                      'by_rank_numerator':{r:sum(c['numerator'] for c in cells if c['rank']==r)
                                           for r in range(4,11)},
                      'physical_integer_numerators':cells}
    assert result['low']['numerator']==result['high']['numerator']
    assert result['alternating']['probability']<result['low']['probability']
    return result

if __name__=='__main__':
    print('H640_FOUR_EXACT '+json.dumps(analyze(),sort_keys=True))
