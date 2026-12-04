"""Descriptive mechanism audit: just-in-time singleton successor is binary.

Uses original game engine and actual hands ONLY in the independent auditor.
No opponent private cards enter the candidate or counterfactual base action.
The selection of the first forced prefetch is descriptive, not randomized.
"""
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from prefetch_aware_standard import candidate,reference,paired


def analyze(n,start,count,audit=30):
    plan=candidate(n)
    base=reference(n)
    old,new=bytearray(count),bytearray(count)
    first_prefetch=0
    hit=0
    miss=0
    wins_after_hit=0
    reference_wins_after_hit=0
    reference_wins_after_miss=0
    first_rescue=None
    first_regression=None
    hit_example=None
    miss_example=None
    for k in range(count):
        seed=start+k
        hands=deal(n,Random(seed))
        bw,bh=play(hands,base,trace=True,cards_per_turn=1)
        cw,ch=play(hands,plan,trace=True,cards_per_turn=1)
        old[k],new[k]=bw,cw
        if k<audit:
            assert (independent_replay(hands,ch)>10)==cw
            assert (independent_replay(hands,bh)>10)==bw
        if cw and not bw and first_rescue is None:first_rescue=seed
        if bw and not cw and first_regression is None:first_regression=seed
        remaining=[list(h) for h in hands]
        found=False
        for r,(target,moves,after) in enumerate(ch):
            shown=Counter(value for _,earlier,_ in ch[:r]
                           for _,value in earlier)
            if target<=9 and shown[target+1]==2:
                current={p:tuple(h) for p,h in enumerate(remaining) if h}
                reveals=dict(moves)
                forced=[]
                for p,hand in current.items():
                    if target not in hand and target+1 in hand:
                        regular=plan.base(hand,target,ch[:r],p,Random(0))
                        if regular != target+1 and reveals[p]==target+1:
                            forced.append(p)
                assert len(forced)<=1, (n,seed,r,forced)
                if forced and not found:
                    found=True
                    first_prefetch+=1
                    # Unique successor is a mathematical given.
                    assert sum(v==target+1 for _,v in moves)==1
                    advancing=sum(v==target for _,v in moves)==1
                    if advancing:
                        assert after>=target+2, (n,seed,r,target,after)
                        hit+=1
                        wins_after_hit+=int(cw)
                        reference_wins_after_hit+=int(bw)
                        if hit_example is None:hit_example=seed
                    else:
                        assert after==target,(n,seed,r,target,after)
                        assert not cw,("burned last successor but won",seed)
                        miss+=1
                        reference_wins_after_miss+=int(bw)
                        if miss_example is None:miss_example=seed
            for p,v in moves:
                remaining[p].remove(v)
    assert first_prefetch==hit+miss
    print("PREFETCH_MECHANISM",n,start,count,
          "reference_wins",sum(old),"candidate_wins",sum(new),
          "paired",paired(new,old),
          "first_override_deals",first_prefetch,
          "immediate_hits",hit,"immediate_misses",miss,
          "candidate_wins_after_hit",wins_after_hit,
          "base_wins_after_hit",reference_wins_after_hit,
          "base_wins_after_miss",reference_wins_after_miss,
          "hit_seed",hit_example,"miss_seed",miss_example,
          "rescue_seed",first_rescue,"regression_seed",first_regression,
          flush=True)


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("players",type=int,choices=(4,5,6))
    a.add_argument("start",type=int)
    a.add_argument("count",type=int)
    q=a.parse_args()
    analyze(q.players,q.start,q.count)
