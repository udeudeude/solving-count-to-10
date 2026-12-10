"""H390 private rank-to-round windows: mathematical necessity only.

Neither opponent actual cards nor an omniscient residual world is consulted.
Physical rank multiplicity belongs to H382's separate own-hand/public-history
certificate; this module consumes only its resulting distinct needed ranks.
"""
from itertools import combinations

def ceildiv(a,b):
    if not isinstance(a,int) or not isinstance(b,int) or b<=0:
        raise ValueError("positive integer denominator required")
    return -(-a//b)

def rank_window(target,rank,players,rounds):
    if players not in (4,5,6) or not isinstance(rounds,int) or rounds<1:
        raise ValueError("FOUR/FIVE/SIX one-card rounds only")
    if not (1<=target<=rank<=10):
        raise ValueError("rank must be needed, target/rank from 1 to 10")
    return (ceildiv(rank-target+1,players),
            rounds+1-ceildiv(11-rank,players))

def private_appointments(target,necessary,players,rounds):
    """Every locally necessary target-rank assignment to distinct rounds.

    These schedules merely respect global count capacity and ONE seat's
    time slots. Real opponent cards may still prevent all of them.
    """
    if players not in (4,5,6) or not isinstance(rounds,int) or rounds<1:
        raise ValueError("valid standard players and future rounds")
    if not 1<=target<=10:
        raise ValueError("target must be unfinished")
    vals=tuple(necessary)
    if tuple(sorted(set(vals)))!=vals or any(v<target or v>10 for v in vals):
        raise ValueError("distinct ascending still-required private monopolies")
    if 11-target>players*rounds or len(vals)>rounds:
        return ()
    windows=[rank_window(target,v,players,rounds) for v in vals]
    return tuple(slot for slot in combinations(range(1,rounds+1),len(vals))
                 if all(lo<=r<=hi
                        for (lo,hi),r in zip(windows,slot)))

def private_certificate(target,necessary,players,rounds):
    """Exact logical necessity: impossible / forced now / not forced now.

    A 'forced' card is necessary for any win but not a guarantee of winning.
    """
    slots=private_appointments(target,necessary,players,rounds)
    if not slots:
        return dict(status="impossible",forced_now=None,appointments=0)
    vals=tuple(necessary)
    if vals and all(r[0]==1 for r in slots):
        return dict(status="forced",forced_now=vals[0],
                    appointments=len(slots))
    return dict(status="optional",forced_now=None,appointments=len(slots))

if __name__=="__main__":
    for args in ((5,(5,),4,2),(5,(5,6),4,3),
                 (1,(1,2,3),5,3),(6,(6,9,10),6,3)):
        print("H390_EXACT",args,private_certificate(*args))
