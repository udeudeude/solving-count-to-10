"""H146: independently measure H141's PUBLIC world-support size, not win rates.

This corrects conflating cap-overflow with publicly impossible cutoffs. 
Only public attributed LAST opening history enters the census function.
Original physical hands are used strictly by the source simulator/auditor.
"""
import argparse
from collections import Counter
from functools import lru_cache
from random import Random

from exact_belief import candidate_pairs,prior_play_compatible
from final_round_reservation import independent_replay
from game import deal,play
from h139_coherent_collision_standard import CoherentCollisionStandard
from h141_selfconsistent_five import H141TrueOpeningFive,changed_five_plan


def public_world_count_five(prefix):
    prefix=tuple(prefix)
    if len(prefix)!=4 or any(tuple(p for p,_ in plays)!=tuple(range(5))
                             for _before,plays,_after in prefix):
        raise ValueError("requires four complete attributable one-card FIVE rounds")
    target=prefix[-1][2]
    seen=Counter(v for _before,plays,_after in prefix for _p,v in plays)
    left=tuple(3-seen[v] for v in range(1,11))
    if min(left)<0 or sum(left)!=10:
        raise ValueError("not a physical 30-card prefix")
    if target>10:return 0,"success"
    if any(left[v-1]==0 for v in range(target,11)):
        return 0,"publicly_impossible"

    pool=[v for v in range(1,11) for _ in range(left[v-1])]
    possibilities=candidate_pairs(pool)
    reference=CoherentCollisionStandard(5,"last")
    local_options=[]
    for player in range(5):
        choices=tuple(pair for pair in possibilities
                      if prior_play_compatible(reference,pair,prefix,player))
        if not choices:
            raise AssertionError(("no compatible hypothetical remaining pair",player))
        local_options.append(choices)

    @lru_cache(maxsize=None)
    def worlds(seat,remaining):
        if seat==5:
            return int(not any(remaining))
        n=0
        for pair in local_options[seat]:
            a,b=pair[0]-1,pair[1]-1
            if remaining[a] < (2 if a==b else 1) or remaining[b]<1:
                continue
            next_left=list(remaining)
            next_left[a]-=1;next_left[b]-=1
            n+=worlds(seat+1,tuple(next_left))
        return n

    count=worlds(0,left)
    if count==0:
        raise AssertionError("source-reachable un-depleted public prefix has zero world support")
    if count<=1000:return count,"1_1000"
    if count<=5000:return count,"1001_5000"
    if count<=10000:return count,"5001_10000"
    return count,"gt10000"


def cohort(start,n,audit=12):
    if n<2 or not 0<=audit<=n:raise ValueError("n>=2 and 0<=audit<=n")
    opening=CoherentCollisionStandard(5,"last")
    counts=Counter()
    positive=[]
    witnessed={}
    for i in range(n):
        seed=start+i
        physical=deal(5,Random(seed))
        won,trace=play(physical,opening,Random(seed+10000000),
                       trace=True,cards_per_turn=1)
        if i<audit:
            assert (independent_replay(physical,trace)>10)==won
            candidate_win,candidate_trace=play(
                physical,H141TrueOpeningFive("last",5000,2),
                Random(seed+10000000),trace=True,cards_per_turn=1)
            assert candidate_trace[:4]==trace[:4]
            assert (independent_replay(physical,candidate_trace)>10)==candidate_win
        if len(trace)<4:
            counts["early_before_four"]+=1
            continue
        prefix=trace[:4]
        worlds,kind=public_world_count_five(prefix)
        counts[kind]+=1
        if worlds:positive.append(worlds)
        witnessed.setdefault(kind,seed)
        if i<audit:
            reported=changed_five_plan(prefix,"last",1000,2)[2][0]
            assert reported==worlds,(seed,kind,worlds,reported)
            if worlds:
                hands=[list(h) for h in physical]
                for _t,moves,_a in prefix:
                    for p,v in moves:hands[p].remove(v)
                assert all(len(h)==2 for h in hands)
                assert all(prior_play_compatible(
                    opening,tuple(sorted(hands[p])),prefix,p) for p in range(5))
        if (i+1)%250==0:
            print("H146_PROGRESS",start,i+1,dict(counts),flush=True)
    assert sum(counts.values())==n
    positive.sort()
    q=lambda frac:positive[min(len(positive)-1,int(frac*(len(positive)-1)))] if positive else 0
    print("H146_CENSUS",start,n,"counts",dict(counts),
          "eligible",len(positive),
          "world_quantiles",{"median":q(0.5),"p90":q(.9),"p99":q(.99),
                             "max":max(positive,default=0)},
          "witnesses",witnessed,flush=True)
    return counts,positive


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=12)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
