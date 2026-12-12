"""H558: private seat-priority first-row codebook, STANDARD FOUR/FIVE/SIX.

Selected from exploratory 3,000 original-deal training seeds per count.
This program evaluates 10,000 entirely different development validation deals
per count, paired with the preexisting H543 low-extinction rank4 chart.
This is opening-only, not H384/H398/H196 complete-game championship evidence.
All live actions use only acting seat's hand, public seat number and static chart.
"""
from collections import Counter
from math import comb
from random import Random
from game import deal
from h543_four_rank_mask_trial import role_pick, RISK

PRIORITY={
    4:((1,4),(3,2),(4,1),(2,3)),
    5:((4,1),(1,4),(2,),(3,),(2,3)),
    6:((1,4),(1,4),(2,4),(2,),(3,),(3,)),
}
START={4:20413100000,5:20413200000,6:20413300000}
N=10000

def priority_pick(hand,seat,n):
    if n not in PRIORITY or not 0 <= seat < n or not hand:
        raise ValueError("own hand and 4/5/6 original seat required")
    for rank in PRIORITY[n][seat]:
        if rank in hand:
            return rank
    high=[v for v in hand if v >= 5]
    if high:
        duplicate=[v for v in high if hand.count(v) >= 2]
        return max(duplicate if duplicate else high)
    return min(hand)

def score(plays):
    assert len(plays) in (4,5,6) and all(1 <= x <= 10 for x in plays)
    counts=Counter(plays)
    target=1
    while target <= 10 and counts[target] == 1:
        target+=1
    return (int(target >= 5),int(target >= 4),
            int(any(counts[r] == 3 for r in range(target,11))),
            target)

def exact_p(rescues,regressions):
    n=rescues+regressions
    return min(1.,2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))/2**n) if n else 1.

def trial(n,games=N):
    if n not in START or not 1 <= games <= N:
        raise ValueError("only frozen 4/5/6 development validation blocks")
    counts={"risk":[0,0,0],"priority":[0,0,0]}
    flags={label:[bytearray(games) for _ in range(3)] for label in counts}
    witness={}
    for i in range(games):
        seed=START[n]+i
        hands=deal(n,Random(seed))
        assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(v for hand in hands for v in hand)==Counter({r:3 for r in range(1,11)})
        base=tuple(role_pick(hand,s,n,RISK[n]) for s,hand in enumerate(hands))
        candidate=tuple(priority_pick(hand,s,n) for s,hand in enumerate(hands))
        assert all(base[s] in hands[s] and candidate[s] in hands[s] for s in range(n))
        for label,plays in (("risk",base),("priority",candidate)):
            result=score(plays)
            for j in range(3):
                flags[label][j][i]=result[j]
                counts[label][j]+=result[j]
        if flags["priority"][0][i]!=flags["risk"][0][i]:
            tag="through4_rescue" if flags["priority"][0][i] else "through4_regression"
            witness.setdefault(tag,{"seed":seed,"risk":base,"priority":candidate})
    metrics={}
    for j,key in enumerate(("through4","through3","fatal")):
        a,b=flags["priority"][j],flags["risk"][j]
        rescues=sum(x and not y for x,y in zip(a,b))
        regressions=sum(y and not x for x,y in zip(a,b))
        metrics[key]={"risk":counts["risk"][j],"priority":counts["priority"][j],
                      "rescues":rescues,"regressions":regressions,
                      "exact_p":exact_p(rescues,regressions),
                      "blocks":[[sum(b[lo:hi]),sum(a[lo:hi])]
                                for lo,hi in ((0,games//2),(games//2,games))]}
    result={"n":n,"start":START[n],"games":games,"opening_only":True,
            "original_physical_30_card_decks":True,
            "predealt_private_priority":PRIORITY[n],
            "metrics":metrics,"witness":witness,
            "flags_hex":{label:{key:bytes(flags[label][j]).hex()
                                 for j,key in enumerate(("through4","through3","fatal"))}
                         for label in ("risk","priority")},
            "no_championship_holdout":True}
    return result

if __name__=="__main__":
    import argparse,json
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,required=True,choices=(4,5,6))
    p.add_argument("--games",type=int,default=N)
    a=p.parse_args()
    print("H558_COMPLETE "+json.dumps(trial(a.players,a.games),sort_keys=True),flush=True)
