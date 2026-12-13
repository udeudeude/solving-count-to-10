"""H639 finite exhaustive DP: which original FOUR triple-rank extinctions can occur?

All rank copies are physical, each of ranks1..10 occurs exactly THREE times.
Counts allocated to legal 8/8/7/7 private hands. A selected set of three
seats playing one future rank k has NECESSARY AND SUFFICIENT local
inequalities under the actual publicly nominated H637 charter.
No stochastic model and no opponents' hidden cards in the actual protocol.
"""
from functools import lru_cache
from itertools import combinations
import json
from h637_tiered_filler_information import CHART,first_action
from h637_original_slot_weights import SIZES

@lru_cache(None)
def allocations(total,seats):
    if seats==1:return ((total,),)
    return tuple((c,)+rest for c in range(total+1)
                 for rest in allocations(total-c,seats-1))
TRIPLES=allocations(3,4)

def exact_witness(rank,seats,mode='alternating'):
    """Return an actual deck partition witnessing death, or exact None."""
    if not (4<=rank<=10 and len(seats)==3 and
            len(set(seats))==3 and all(0<=s<4 for s in seats)):
        raise ValueError('future rank 4..10, three distinct FOUR seats')
    if mode not in ('low','high','alternating'):
        raise ValueError('public filler mode')
    chosen=set(seats)
    allowed=[]
    for r in range(1,11):
        options=[]
        for v in TRIPLES:
            if r==rank and any(v[s]!=int(s in chosen) for s in range(4)):
                continue
            valid=True
            for s in chosen:
                if r<=3:
                    if s in CHART[4][r-1] and v[s]!=0:valid=False
                    if s not in CHART[4][r-1] and v[s]>1:valid=False
                elif r!=rank:
                    small=(mode=='low' or mode=='alternating' and s%2==0)
                    if small and r<rank and v[s]:valid=False
                    if not small and r>rank and v[s]:valid=False
            if valid:options.append(v)
        allowed.append(tuple(options))
    @lru_cache(None)
    def search(r,remaining):
        if r==10:
            return () if not any(remaining) else None
        for a in allowed[r]:
            if any(a[s]>remaining[s] for s in range(4)):continue
            tail=search(r+1,tuple(remaining[s]-a[s] for s in range(4)))
            if tail is not None:return (a,)+tail
        return None
    result=search(0,SIZES[4])
    if result is None:return None
    hands=tuple(tuple(result[r][s] for r in range(10)) for s in range(4))
    actions=tuple(first_action(h,s,4,mode) for s,h in enumerate(hands))
    assert tuple(sum(h) for h in hands)==SIZES[4]
    assert all(sum(h[r] for h in hands)==3 for r in range(10))
    assert actions.count(rank)==3
    assert all(actions[s]==rank for s in chosen)
    return {'rank':rank,'chosen':tuple(sorted(chosen)),
            'hands':hands,'actions':actions}

def audit():
    out={}
    for mode in ('low','high','alternating'):
        cases=[z for k in range(4,11) for seats in combinations(range(4),3)
               if (z:=exact_witness(k,seats,mode)) is not None]
        out[mode]={'possible':len(cases),'total':28,
                   'by_rank':{r:sum(z['rank']==r for z in cases)
                              for r in range(4,11)},
                   'first_witness':cases[0] if cases else None}
    return out
if __name__=='__main__':
    print('H639_FOUR_EXACT '+json.dumps(audit(),sort_keys=True))
