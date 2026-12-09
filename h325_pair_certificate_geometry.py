"""H325 exact private TWO-COPY residual monopoly certificate across 4/5/6.

Structural finite-slot theorem, NOT a whole-game strategy, nor an actual
policy-conditioned probability. One needed target copy is publicly spent,
so precisely two copies survive. Predeal designated owner claims if held.
Any nonowner with BOTH survivors can claim without owner collision.
"""
from math import comb
from h324_two_copy_owner_geometry import AFTER_ONE, AFTER_TWO

def theory(sizes, owner):
    if len(sizes) not in (4,5,6) or not 0<=owner<len(sizes):
        raise ValueError("STANDARD 4/5/6 and valid nominated owner required")
    n=sum(sizes)
    baseline=comb(n,2)-comb(n-sizes[owner],2)
    certified=baseline+sum(comb(sizes[p],2)
                           for p in range(len(sizes)) if p!=owner)
    denom=comb(n,2)
    assert 0<=baseline<=certified<=denom
    return baseline,certified,certified-baseline,denom

def independent_pairs(sizes,owner):
    physical=[p for p,qty in enumerate(sizes) for _ in range(qty)]
    baseline=certified=addition=collision=total=0
    for a in range(len(physical)):
        for b in range(a+1,len(physical)):
            total+=1
            p,q=physical[a],physical[b]
            owner_claim=owner in (p,q)
            nonowner_pair=(p==q and p!=owner)
            claimers=int(owner_claim)+int(nonowner_pair)
            assert claimers<=1,("two-copy capacity violation",p,q,owner)
            baseline+=int(owner_claim)
            certified+=int(claimers==1)
            addition+=int(nonowner_pair)
            collision+=int(claimers==2)
    assert not collision
    return baseline,certified,addition,total

def verify():
    rows=[]
    for stage,all_counts in (("after_one",AFTER_ONE),("after_two",AFTER_TWO)):
        for players,sizes in all_counts.items():
            for owner in range(players):
                a=theory(sizes,owner)
                b=independent_pairs(sizes,owner)
                assert a==b,(stage,players,owner,a,b)
                rows.append((stage,players,owner,*a))
    assert theory(AFTER_ONE[4],0)==(154,205,51,325)
    assert theory(AFTER_ONE[5],0)==(110,150,40,300)
    assert theory(AFTER_ONE[6],0)==(86,116,30,276)
    assert theory(AFTER_TWO[4],0)==(111,146,35,231)
    assert theory(AFTER_TWO[5],0)==(70,94,24,190)
    assert theory(AFTER_TWO[6],0)==(48,63,15,153)
    return rows

if __name__=="__main__":
    for row in verify():print("H325_VERIFIED",*row,flush=True)
