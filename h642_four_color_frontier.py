"""H642 exact 16 FOUR low/high seat charters: future-rank death vs rank4 progress.

ORIGINAL 30 distinguishable deal slots, 8/8/7/7 capacities, three copies of
each rank. First row one simultaneous publicly attributed card per seat,
private rank1..3 nomination/multiplicity certificate fixed from H637.
No actual complete-game win probability is evaluated.
"""
from functools import lru_cache
from itertools import combinations,permutations
from math import comb,factorial
import json
from h637_tiered_filler_information import CHART
from h639_four_exact_rank_death import TRIPLES
CAPS=(8,8,7,7)
DEN=factorial(30)//factorial(3)**10

def count_allowed(allowed):
    @lru_cache(None)
    def go(r,left):
        if r==10:return int(not any(left))
        total=0
        for a in allowed[r]:
            if any(a[s]>left[s] for s in range(4)):continue
            ways=1
            for s in range(4):ways*=comb(left[s],a[s])
            total+=ways*go(r+1,tuple(left[s]-a[s] for s in range(4)))
        return total
    return go(0,CAPS)

def fatal_pattern(rank,seats,mask):
    chosen=set(seats)
    allowed=[]
    for r in range(1,11):
        options=[]
        for a in TRIPLES:
            if r==rank and any(a[s]!=int(s in chosen) for s in range(4)):continue
            ok=True
            for s in chosen:
                if r<=3:
                    if s in CHART[4][r-1] and a[s]:ok=False
                    if s not in CHART[4][r-1] and a[s]>=2:ok=False
                elif r!=rank:
                    low=bool(mask&(1<<s))
                    if low and r<rank and a[s]:ok=False
                    if not low and r>rank and a[s]:ok=False
            if ok:options.append(a)
        allowed.append(tuple(options))
    return count_allowed(allowed)

def count_through_four(actions,mask):
    if tuple(sorted(actions))!=(1,2,3,4):raise ValueError('four unique first-row ranks')
    allowed=[]
    for r in range(1,11):
        options=[]
        for a in TRIPLES:
            ok=True
            for s in range(4):
                intended=actions[s]
                if r<=3:
                    claimant=(a[s]>=2 or a[s]==1 and s in CHART[4][r-1])
                    if r<intended and claimant:ok=False
                    if r==intended and not claimant:ok=False
                elif r==4 and intended==4 and a[s]==0:ok=False
                elif r>4 and intended==4 and not(mask&(1<<s)) and a[s]:ok=False
            if ok:options.append(a)
        allowed.append(tuple(options))
    return count_allowed(allowed)

def analyze():
    rows=[]
    for mask in range(16):
        death=sum(fatal_pattern(r,seats,mask)
                  for r in range(4,11) for seats in combinations(range(4),3))
        reach=sum(count_through_four(actions,mask)
                  for actions in permutations((1,2,3,4)))
        rows.append({'mask':mask,
                    'low_seats':[s for s in range(4) if mask&(1<<s)],
                    'death_numerator':death,'death_probability':death/DEN,
                    'reach_rank4_numerator':reach,
                    'reach_rank4_probability':reach/DEN})
    for r in rows:
        r['pareto_efficient']=not any(
            (q['death_numerator']<=r['death_numerator'] and
             q['reach_rank4_numerator']>=r['reach_rank4_numerator'] and
             (q['death_numerator']<r['death_numerator'] or
              q['reach_rank4_numerator']>r['reach_rank4_numerator']))
            for q in rows)
    old,new=rows[5],rows[9]
    assert new['death_numerator']==4267013940510720000
    assert new['reach_rank4_numerator']==723355576918046392320000
    assert old['death_numerator']==4817335273820160000
    assert old['reach_rank4_numerator']==243450678641935564800000
    assert new['death_numerator']<old['death_numerator']
    assert new['reach_rank4_numerator']>old['reach_rank4_numerator']
    assert [r['mask'] for r in rows if r['pareto_efficient']]==[9,11,13,14,15]
    return {'denominator':DEN,'rows':rows,'best_mask_for_two_objectives':9,
            'restriction':'Exact FIRST-ROW restricted charter frontier, NOT whole-game victory rate'}
if __name__=='__main__':
    print('H642_FOUR_EXACT '+json.dumps(analyze(),sort_keys=True))
