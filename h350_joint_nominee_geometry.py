"""H350: exact first-round joint ranks 1/2 certificate-nomination geometry.

Original 30-card 4/5/6 STANDARD physical deals. Each seat claims 1 if it
holds >=2 copies or is its sole public singleton nominee; otherwise claims 2
if it holds >=2 copies or is one of at most two public rank2 singleton nominees;
otherwise selects a rank>=3 certified filler. This isolates the two-rank
decision in H348 promote2. Neither a full game nor a posterior update.
"""
import json
from functools import lru_cache
from itertools import combinations
from math import comb

CAPACITIES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
TOTAL = comb(30,3)*comb(27,3)  # 11,875,500 equiprobable rank-slot placements


def occupancy(seats, copies=3):
    if not seats:
        if copies==0:
            yield ()
        return
    for count in range(min(3,copies)+1):
        for remainder in occupancy(seats-1,copies-count):
            yield (count,)+remainder


@lru_cache(maxsize=3)
def physical_worlds(sizes):
    if sum(sizes)!=30 or min(sizes)<3:
        raise ValueError("full original physical deck and valid seats required")
    worlds=[]
    for ones in occupancy(len(sizes)):
        first=1
        for size,a in zip(sizes,ones):
            first*=comb(size,a)
        for twos in occupancy(len(sizes)):
            if any(a+b>size for size,a,b in zip(sizes,ones,twos)):
                continue
            weight=first
            for size,a,b in zip(sizes,ones,twos):
                weight*=comb(size-a,b)
            worlds.append((ones,twos,weight))
    assert sum(w for _,_,w in worlds)==TOTAL
    return tuple(worlds)


def exact_joint(players,rank1_nominee=0,rank2_nominees=(1,4)):
    if players not in CAPACITIES or rank1_nominee not in range(players):
        raise ValueError("original FOUR/FIVE/SIX only")
    if (len(rank2_nominees)>2 or
        len(set(rank2_nominees))!=len(rank2_nominees) or
        any(seat not in range(players) for seat in rank2_nominees)):
        raise ValueError("zero to two distinct rank2 nominees required")
    out={key:0 for key in (
        "total","rank1_unique","rank2_unique","both_unique",
        "rank1_double","rank2_double",
        "rank2_double_after_rank1_unique","rank2_triple")}
    for ones,twos,weight in physical_worlds(CAPACITIES[players]):
        rank1=tuple(a>=2 or (a==1 and seat==rank1_nominee)
                    for seat,a in enumerate(ones))
        n1=sum(rank1)
        n2=sum(not rank1[seat] and
               (a>=2 or (a==1 and seat in rank2_nominees))
               for seat,a in enumerate(twos))
        out["total"]+=weight
        out["rank1_unique"]+=weight*(n1==1)
        out["rank2_unique"]+=weight*(n2==1)
        out["both_unique"]+=weight*(n1==1 and n2==1)
        out["rank1_double"]+=weight*(n1==2)
        out["rank2_double"]+=weight*(n2==2)
        out["rank2_double_after_rank1_unique"]+=weight*(n1==1 and n2==2)
        out["rank2_triple"]+=weight*(n2==3)
    assert out["total"]==TOTAL and out["rank2_triple"]==0
    return out


def all_candidates(players):
    return [(nom,exact_joint(players,0,nom))
            for size in (0,1,2)
            for nom in combinations(range(players),size)]


def report():
    results={}
    for players in (4,5,6):
        results[str(players)]={}
        trials=all_candidates(players)
        for count in (0,1,2):
            ranked=sorted((item for item in trials
                           if len(item[0])==count),
                          key=lambda item:(-item[1]["both_unique"],
                                           item[1]["rank2_double"],item[0]))
            results[str(players)][str(count)]=dict(
                best_nominees=ranked[0][0],best=ranked[0][1],
                worst_nominees=ranked[-1][0],worst=ranked[-1][1])
    assert [results[str(p)]["1"]["best"]["both_unique"]
            for p in (4,5,6)]==[6285300,5353640,4449000]
    assert [results[str(p)]["2"]["best"]["both_unique"]
            for p in (4,5,6)]==[6145300,5346440,4644750]
    print("H350_EXACT "+json.dumps(results,sort_keys=True),flush=True)
    return results


if __name__=="__main__":
    report()
