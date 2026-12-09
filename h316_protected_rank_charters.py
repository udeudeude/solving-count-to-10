"""H316: original STANDARD first-round public rank-collision charters.

At most two PUBLIC singleton nominees per protected rank. Any seat with
at least two private copies can play its own duplicated protected rank, or
play an unprotected rank. No one sees another hand. These are first-round
protocols, NOT complete-game champion strategies.
"""
from collections import Counter
from random import Random
from game import deal
from evolved_codebook import BookSix

CHARTS = {
  4: ((0,), (0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(1,2),(2,3),(1,3)),
  5: ((0,), (0,1),(1,2),(2,3),(3,4),(4,0),(1,3),(2,4)),
  6: ((0,3),(1,4),(2,5),(3,0),(4,1),(5,2)),
}
HAND_SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
MODES = ("duplicate_cyclic","low","high")
BOOK = BookSix()

def audit_chart():
    for n,chart in CHARTS.items():
        for rank,nom in enumerate(chart,1):
            assert 1 <= len(nom) <= 2 and len(nom)==len(set(nom))
            assert all(0 <= s < n for s in nom)
        for seat,size in enumerate(HAND_SIZES[n]):
            forbidden=sum(seat not in nom for nom in chart)
            assert forbidden < size, (n,seat,forbidden,size)

def safe_values(hand, seat, players):
    return sorted(v for v in set(hand) if
                  v > len(CHARTS[players]) or hand.count(v)>=2
                  or seat in CHARTS[players][v-1])

def charter_action(hand, seat, players, mode="duplicate_cyclic"):
    """Legal one-card FIRST ROUND action from only own hand and public role."""
    if players not in CHARTS or mode not in MODES:
        raise ValueError("predeclared STANDARD chart/mode required")
    if not 0<=seat<players or len(hand)!=HAND_SIZES[players][seat]:
        raise ValueError("first-round private hand size/seat mismatch")
    chart=CHARTS[players]
    if hand.count(1)>=2 or (hand.count(1)==1 and seat in chart[0]):
        return 1
    allowed=[v for v in safe_values(hand,seat,players) if v!=1]
    assert allowed,("chart unexpectedly trapped an active seat",players,seat,hand)
    if players==6:
        base=BOOK(hand,1,(),seat,Random(0))
    else:
        # A LEGAL nonchampion comparator for FOUR/FIVE; do not infer victories.
        anchor=1+(2*seat+1)%10
        base=min(set(hand),key=lambda v:((v-anchor)%10,v))
    if base in allowed:
        return base
    if mode=="low": return min(allowed)
    if mode=="high":return max(allowed)
    duplicates=[v for v in allowed if hand.count(v)>=2]
    pool=duplicates if duplicates else allowed
    anchor=2+(3*seat%9)
    return min(pool,key=lambda v:((v-anchor)%9,v))

def opening(players, hands, mode="duplicate_cyclic"):
    if tuple(map(len,hands))!=HAND_SIZES[players]:
        raise ValueError("original initial-hand sizes required")
    cards=tuple(charter_action(hand,seat,players,mode)
                for seat,hand in enumerate(hands))
    hist=Counter(cards)
    assert all(hist[r]<=2 for r in range(1,len(CHARTS[players])+1))
    return dict(cards=cards,
                unique1=int(hist[1]==1),
                unique1and2=int(hist[1]==1 and hist[2]==1),
                protected_triple=int(any(hist[r]==3 for r in
                                         range(1,len(CHARTS[players])+1))),
                future_triple=int(any(hist[r]==3 for r in range(2,11))),
                rank2_triple=int(hist[2]==3),
                rank10_triple=int(hist[10]==3))

def exact_local_hands():
    """Independently exhaust ALL own-hand multiplicity vectors, not sampled."""
    audit_chart()
    totals={}
    def vectors(rank,left,values):
        if rank==11:
            if not left:yield tuple(values)
            return
        for k in range(min(left,3)+1):
            values.append(k)
            yield from vectors(rank+1,left-k,values)
            values.pop()
    for n in (4,5,6):
        num=0
        for seat,size in enumerate(HAND_SIZES[n]):
            for v in vectors(1,size,[]):
                hand=tuple(rank for rank,k in enumerate(v,1) for _ in range(k))
                assert safe_values(hand,seat,n)
                for mode in MODES:
                    action=charter_action(hand,seat,n,mode)
                    assert action in hand and action in safe_values(hand,seat,n)
                num+=1
        totals[n]=num
    return totals

def cohort(players, start, count):
    """Opening-only, paired SAME ORIGINAL physical deals across modes."""
    if players not in CHARTS or not 2<=count<=200000:
        raise ValueError("STANDARD opening diagnostics")
    modes={k:Counter() for k in MODES}
    comp=Counter()
    for i in range(count):
        hands=deal(players,Random(start+i))
        assert tuple(map(len,hands))==HAND_SIZES[players]
        assert Counter(x for h in hands for x in h)==Counter({r:3 for r in range(1,11)})
        for mode in MODES:
            x=opening(players,hands,mode)
            for key in ("unique1","unique1and2","protected_triple",
                        "future_triple","rank2_triple","rank10_triple"):
                modes[mode][key]+=x[key]
        if players==6:
            cards=[BOOK(hand,1,(),seat,Random(0))
                   for seat,hand in enumerate(hands)]
            c=Counter(cards)
            comp["unique1"]+=int(c[1]==1)
            comp["rank1_triple"]+=int(c[1]==3)
            comp["future_triple"]+=int(any(c[r]==3 for r in range(2,11)))
        if (i+1)%25000==0:
            print("H316_PROGRESS",players,start,i+1,flush=True)
    import json
    result={"players":players,"start":start,"games":count,
            "protected_ranks":len(CHARTS[players]),
            "scope":"OPENING ONLY, no complete-game victory estimate",
            "modes":{k:dict(v) for k,v in modes.items()},
            "six_book_reference":dict(comp) if players==6 else None}
    print("H316_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    a=p.parse_args()
    print("H316_EXHAUSTIVE_PRIVATE",exact_local_hands(),flush=True)
    cohort(a.players,a.start,a.count)
