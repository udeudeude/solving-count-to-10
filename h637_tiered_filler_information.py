"""Exact physical initial-hand marginal mutual information, H637; not full-game wins."""
from collections import Counter
from math import log2
import json
from h637_original_slot_weights import SIZES,private_hands
CHART={4:((2,),(0,),(1,2)),5:((0,),(1,),(2,3)),6:((0,),(1,),(2,3))}
def first_action(counts,seat,players,filler):
    if filler not in ('low','high','alternating'):raise ValueError('charter')
    for r,nominees in enumerate(CHART[players],1):
        if counts[r-1]>=2 or (counts[r-1]==1 and seat in nominees):return r
    candidates=[r for r in range(4,11) if counts[r-1]]
    if candidates:
        small=(filler=='low' or filler=='alternating' and seat%2==0)
        return min(candidates) if small else max(candidates)
    return max(r for r in (1,2,3) if counts[r-1])
def information(table,rank):
    total=sum(table.values())
    tab={(a,x):w for (a,x),w in table.items() if a!=rank}
    mass=sum(tab.values())
    if not mass:return 0.
    ma=Counter();mx=Counter()
    for (a,x),w in tab.items():ma[a]+=w;mx[x]+=w
    return sum(w/total*log2(w*mass/(ma[a]*mx[x])) for (a,x),w in tab.items() if w)
def analyze(players,filler):
    out=[]
    for seat,size in enumerate(SIZES[players]):
        tabs={r:Counter() for r in range(4,11)}
        for c,w in private_hands(size):
            a=first_action(c,seat,players,filler)
            for r in tabs:
                residual=c[r-1]-int(a==r)
                assert 0<=residual<=3
                tabs[r][a,residual]+=w
        out += [{'seat':seat,'rank':r,'bits':information(tab,r)} for r,tab in tabs.items()]
    rank_bits={r:sum(x['bits'] for x in out if x['rank']==r)/players for r in range(4,11)}
    return {'players':players,'filler':filler,'charter':CHART[players],
            'rank_bits':rank_bits,'mean_ranks_4_to_7':sum(rank_bits[r] for r in (4,5,6,7))/4,
            'by_seat':out,'caveat':'Marginal external observer, NOT receiver-private-hand conditioned full-row posterior or game wins'}
if __name__=='__main__':
    for n in (4,5,6):
        for f in ('low','high','alternating'):
            print('H637_EXACT '+json.dumps(analyze(n,f),sort_keys=True),flush=True)
