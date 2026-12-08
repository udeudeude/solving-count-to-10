"""Independent H277 world-by-world brute-force sceptic (no H277 import).

Enumerate physical slot world masses and 80 deliberately correlated posterior
mass distributions for each of FOUR/FIVE/SIX. For all 16/32/64 claimant
subsets, check direct claims against graph-cut identity, and for each pair
and disjoint selected subset verify the exact discrete second difference.
"""
from itertools import combinations
from math import comb
from fractions import Fraction
from random import Random

rng=Random(772277)
checks=0
for caps in ((3,3,2,2),(3,)*5,(3,)*6):
    n=len(caps)
    pairs={(i,j):(comb(caps[i],2) if i==j else caps[i]*caps[j])
           for i in range(n) for j in range(i,n)}
    assert sum(pairs.values())==comb(sum(caps),2)
    for trial in range(81):
        ws=pairs if trial==0 else {key:rng.randrange(13) for key in pairs}
        for lam in (Fraction(0),Fraction(1,2),Fraction(7,10),Fraction(1),
                    Fraction(2),Fraction(3)):
            scores={}
            for mask in range(1<<n):
                own={s for s in range(n) if mask>>s&1}
                # Independent physical simulator: each split owner acts
                # if elected; a monopolist acts with a sound private proof.
                explicit=sum(w*(1 if a==b or ((a in own)^(b in own))
                                else -lam if a in own and b in own else 0)
                             for (a,b),w in ws.items())
                monopoly=sum(w for (a,b),w in ws.items() if a==b)
                cut=sum(w for (a,b),w in ws.items()
                        if a!=b and ((a in own)^(b in own)))
                collision=sum(w for (a,b),w in ws.items()
                              if a!=b and a in own and b in own)
                assert explicit == monopoly + cut - lam*collision
                scores[mask]=explicit
                checks+=1
            for a,b in combinations(range(n),2):
                for mask in range(1<<n):
                    if mask&(1<<a|1<<b):continue
                    delta=(scores[mask|(1<<a)|(1<<b)]
                           -scores[mask|(1<<a)]
                           -scores[mask|(1<<b)]
                           +scores[mask])
                    assert delta==-(2+lam)*ws[(a,b)]
                    checks+=1
    expected={4:[(0,33),(Fraction(7,10),Fraction(146,5)),(1,29)],
              5:[(0,69),(1,60),(3,51)],
              6:[(0,99),(1,81),(4,63)]}[n]
    for lam,goal in expected:
        best=max(sum(w*(1 if a==b or bool(mask>>a&1)^bool(mask>>b&1)
                        else -lam if (mask>>a&1 and mask>>b&1) else 0)
                     for (a,b),w in pairs.items())
                 for mask in range(1<<n))
        assert best==goal
print("H277_INDEPENDENT_BRUTE_FORCE_PASS",checks,
      "world/graph identities and quadratic negative second differences")
