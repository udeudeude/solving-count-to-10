"""H330 exact independent slot counting + all-primary original-opening census."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import json
import sys
from game import deal
from standard_champions import champion_standard
from h317_six_rank_firewall import H317Opening

SIZES = {4: (7,7,6,6), 5: (5,5,5,5,5), 6: (4,4,4,4,4,4)}

def check_slot_formula(sizes):
    slots = tuple(seat for seat,size in enumerate(sizes) for _ in range(size))
    N=len(slots)
    expected=comb(N,3)-comb(N-sizes[0],3)+sum(comb(s,3) for s in sizes[1:])
    brute=sum(1 for picks in combinations(range(N),3)
              if 0 in {slots[i] for i in picks}
              or len({slots[i] for i in picks})==1)
    assert expected==brute
    return {"exact_unique": expected, "denominator": comb(N,3)}

def phase_census(players, count, seed, opening):
    totals=Counter()
    for i in range(count):
        physical=deal(players,Random(seed+i))
        assert Counter(v for h in physical for v in h)==Counter({k:3 for k in range(1,11)})
        moves=tuple((seat,opening(tuple(h),1,tuple(),seat,Random(seed+i+10000000)))
                    for seat,h in enumerate(physical))
        assert all(v in physical[seat] for seat,v in moves)
        counts=Counter(v for _,v in moves)
        target=1
        while target<=10 and counts[target]==1:
            target+=1
        if target<=10:
            assert counts[target] in (0,2,3), (players,i,target,counts[target])
            totals[str(counts[target])]+=1
        else:
            totals["already_won"]+=1
    return dict(sorted(totals.items()))

def main(n):
    assert n>0
    for players,sizes in SIZES.items():
        result=check_slot_formula(sizes)
        print("H330_EXACT",players,json.dumps(result,sort_keys=True),flush=True)
        b=phase_census(players,n,3930000000+players*1000000,
                       champion_standard(players))
        print("H330_CHAMPION_PHASE",players,n,json.dumps(b,sort_keys=True),flush=True)
    s=phase_census(6,n,3946000000,H317Opening("duplicate_cyclic"))
    print("H330_H317_PHASE",6,n,json.dumps(s,sort_keys=True),flush=True)

if __name__=="__main__":
    main(int(sys.argv[1]) if len(sys.argv)>1 else 12000)
