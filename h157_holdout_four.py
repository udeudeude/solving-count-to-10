"""H157 independent prospectively frozen H154 FOUR confirmation."""
import argparse
from math import comb, sqrt
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h154_reserve_four import H154ReserveFour
from standard_champions import champion_standard

def exact_paired_p(rescues, regressions):
    n=rescues+regressions
    if not n: return 1.0
    return min(1.0, 2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))/2**n)

def cohort(start,count,audit=60):
    if count<2 or not 0<=audit<=count: raise ValueError("bad holdout configuration")
    old,new=champion_standard(4),H154ReserveFour("reserve_triple_near",2)
    o=c=r=l=changed=0
    witnesses={}
    for i in range(count):
        seed=start+i
        physical=deal(4,Random(seed))
        assert tuple(map(len,physical))==(8,8,7,7)
        a,ta=play(physical,old,Random(seed+10000000),trace=True,cards_per_turn=1)
        b,tb=play(physical,new,Random(seed+10000000),trace=True,cards_per_turn=1)
        o+=int(a);c+=int(b);changed+=int(ta!=tb)
        if b and not a:r+=1;witnesses.setdefault("rescue",seed)
        if a and not b:l+=1;witnesses.setdefault("regression",seed)
        if ta!=tb:witnesses.setdefault("changed",seed)
        if i<audit or ta!=tb:
            for won,trace in ((a,ta),(b,tb)):
                assert (independent_replay(physical,trace)>10)==won,(seed,trace)
                assert all(tuple(p for p,_v in moves)==((0,1,2,3) if j<7 else (0,1))
                           for j,(_t,moves,_a) in enumerate(trace)),seed
        if (i+1)%500==0:
            print("H157_PROGRESS",start,i+1,"H129",o,"H154",c,flush=True)
    assert c-o==r-l
    d=(r-l)/count
    var=((r+l)/count-d*d)*count/(count-1)
    print("H157_HOLDOUT",start,count,"h129_wins",o,"h154_wins",c,
          "rescues",r,"regressions",l,"delta_pp",round(100*d,6),
          "half95_pp",round(196*sqrt(var/count),6),
          "exact_two_sided_p",round(exact_paired_p(r,l),12),
          "changed_deals",changed,"witnesses",witnesses,flush=True)
    return o,c,r,l

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=60)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
