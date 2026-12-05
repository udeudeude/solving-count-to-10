"""Frozen H97 FOUR STANDARD untouched holdout (selected after 500 development).

Preselected risk-tax challenger: gap=1, obsolete preference. All physical
seeds here are entirely disjoint from the developmental pools 6314/6324.
No choice of candidate or parameters is permitted after these results.
"""
from collections import Counter
from random import Random
from game import deal,play
from standard_champions import champion_standard
from frontier_risk_tax_standard import FrontierRiskTax
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


def cohort(start,n=4000,audit=60):
    old=champion_standard(4)
    new=FrontierRiskTax(4,old,1,"obsolete")
    incumbent,challenger=bytearray(n),bytearray(n)
    different=0
    witnesses={}
    for i in range(n):
        seed=start+i
        initial=deal(4,Random(seed))
        a,trace_a=play(initial,old,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
        b,trace_b=play(initial,new,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
        incumbent[i],challenger[i]=a,b
        if a and not b:witnesses.setdefault("regression",seed)
        if b and not a:witnesses.setdefault("rescue",seed)
        assert trace_a[:5]==trace_b[:5]
        if trace_a!=trace_b:
            different+=1
            witnesses.setdefault("changed",seed)
        if i<audit:
            for won,history in ((a,trace_a),(b,trace_b)):
                assert (independent_replay(initial,history)>10)==won
                for r,(_t,moves,_n) in enumerate(history):
                    active=tuple(p for p,h in enumerate(initial) if len(h)>r)
                    assert tuple(p for p,_v in moves)==active
            if trace_a!=trace_b:
                old_moves=trace_a[5][1]
                new_moves=dict(trace_b[5][1])
                t=trace_a[5][0]
                seen=Counter(v for _t,choices,_a in trace_a[:5]
                             for _p,v in choices)
                for p,v in old_moves:
                    if new_moves[p]!=v:
                        assert seen[v]==2 and v>t+1
                        other=new_moves[p]
                        assert other<t or seen[other]<2
    r,l,d,h=paired(challenger,incumbent)
    print("H97_FOUR_FROZEN_CONFIRMATION",start,n,
          "incumbent",sum(incumbent),"candidate",sum(challenger),
          "rescues",r,"regressions",l,
          "gain_pp",round(d,6),"paired_95_half_pp",round(h,6),
          "altered_deals",different,"first_witnesses",witnesses,flush=True)
    return incumbent,challenger


if __name__=="__main__":
    import sys
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 633400000,
           int(sys.argv[2]) if len(sys.argv)>2 else 4000)
