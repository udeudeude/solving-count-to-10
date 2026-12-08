"""H269 independent exhaustive mathematical checker, separate from game engine.

Tests the public target-rank owner together with a private multiplicity
certificate. Every hand has capacity >=2, exactly two target copies remain.
The checker exhausts every public owner, target-copy allocation and baseline
one-card action, for the FOUR/FIVE/SIX third-last-round geometries.
"""
from itertools import product

SIZES={4:(3,3,2,2),5:(3,)*5,6:(3,)*6}
TARGET=9

def check(players):
    capacities=SIZES[players]
    states=extra_unique=target_collisions=0
    for owner in range(players):
        for a in range(players):
            for b in range(a,players):
                hands=[list(range(2,2+s)) for s in capacities]
                hands[a][0]=TARGET
                if a==b:hands[a][1]=TARGET
                else:hands[b][0]=TARGET
                for picks in product(*(range(len(h)) for h in hands)):
                    old=[]
                    improved=[]
                    for s,h in enumerate(hands):
                        proposed=h[picks[s]]
                        alternatives=[v for v in h if v!=TARGET]
                        before=(TARGET if s==owner and TARGET in h else
                           min(alternatives) if proposed==TARGET and alternatives
                           else proposed)
                        # Private certificate: all two remaining target copies
                        # are in this player's hand; nobody else can collide.
                        after=(TARGET if (s==owner and TARGET in h)
                           or h.count(TARGET)==2 else before)
                        assert before in h and after in h
                        old.append(before)
                        improved.append(after)
                    expected=int(TARGET in hands[owner] or
                                 any(h.count(TARGET)==2 for h in hands))
                    assert improved.count(TARGET)==expected, (
                        players,owner,a,b,picks,old,improved,expected)
                    assert improved.count(TARGET)>=old.count(TARGET)
                    extra_unique+=improved.count(TARGET)-old.count(TARGET)
                    target_collisions+=int(improved.count(TARGET)>1)
                    states+=1
    return states,extra_unique,target_collisions

if __name__=="__main__":
    for p in (4,5,6):
        states,gains,collisions=check(p)
        print("H269_CERTIFICATE_COMPLETE",p,
              "cases",states,"additional_unique",gains,
              "target_collisions",collisions)
