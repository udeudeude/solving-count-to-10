"""H155: TRUE initial physical-deal posterior after a MODIFIED SIX opening.

This is the six-player analog of H141, with the actual H139 public
collision-conservation opening used to filter hypothetical hands.
No real opposing hand is passed to a policy. At >10,000 rank worlds,
every seat uses the same preagreed anonymous terminal fallback.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial,prod
from random import Random

from exact_belief import candidate_pairs,prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal,play
from h153_duplicate_reserve import DuplicateReserveFanout
from last_copy_shield_standard import paired
from standard_champions import champion_standard

MODES=("reserve_triple_near","reserve_pair_crowded")


@lru_cache(maxsize=64)
def reserve_six_plan(history,mode="reserve_triple_near",cap=10000,passes=2):
    """Public tables and exact physical posterior mass for three-round SIX."""
    history=tuple(history)
    if (len(history)!=3 or mode not in MODES or
            cap not in (2000,10000) or passes not in (1,2)):
        raise ValueError("registered SIX exact altered-opening planner only")
    if any(tuple(p for p,_v in moves)!=(0,1,2,3,4,5)
           for _t,moves,_a in history):
        raise ValueError("SIX one-card simultaneous attributable history")
    target=history[-1][2]
    shown=Counter(v for _t,moves,_a in history for _p,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=12:
        raise ValueError("invalid SIX residual physical deck")
    if target>10 or any(remaining[v-1]==0 for v in range(target,11)):
        return (),0,(0,0,0,0)
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    candidate_pairs_all=candidate_pairs(pool)
    original=DuplicateReserveFanout(6,mode)
    played=[Counter(v for _t,moves,_a in history for p,v in moves if p==seat)
            for seat in range(6)]
    options=[]
    divisors=[]
    for seat in range(6):
        local=[]
        denominators=[]
        for pair in candidate_pairs_all:
            if not prior_play_compatible(original,pair,history,seat):
                continue
            ref=original(pair,target,history,seat,Random(0))
            if ref not in pair:raise AssertionError("reference nonphysical")
            local.append((pair,pair.index(ref)))
            denominators.append(prod(
                factorial(played[seat][v]+pair.count(v))
                for v in range(1,11)))
        if not local:
            raise AssertionError("no hypothetical private SIX pair")
        options.append(tuple(local))
        divisors.append(tuple(denominators))

    @lru_cache(maxsize=None)
    def world_count(seat,left):
        if seat==6:return int(not any(left))
        total=0
        for pair,_index in options[seat]:
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            following=list(left);following[a]-=1;following[b]-=1
            total+=world_count(seat+1,tuple(following))
        return total
    worlds=world_count(0,remaining)
    if worlds==0:
        raise AssertionError("no physically possible changed SIX opening")
    if worlds>cap:
        return (),0,(worlds,0,0,0)

    weighted=[]
    current=[0]*6
    def enumerate_worlds(seat,left,denominator):
        if seat==6:
            if any(left):raise AssertionError("unallocated physical cards")
            numerator=6**10
            if numerator%denominator:
                raise AssertionError("noninteger initial physical mass")
            weighted.append((tuple(current),numerator//denominator))
            return
        for idx,(pair,_index) in enumerate(options[seat]):
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:continue
            following=list(left);following[a]-=1;following[b]-=1
            current[seat]=idx
            enumerate_worlds(seat+1,tuple(following),
                             denominator*divisors[seat][idx])
    enumerate_worlds(0,remaining,1)
    if len(weighted)!=worlds:raise AssertionError("world-count mismatch")
    mass=sum(w for _idx,w in weighted)
    if not 0<mass<=factorial(30)//factorial(5)**6:
        raise AssertionError("initial-six physical mass outside bound")

    @lru_cache(maxsize=100000)
    def winner(actions):
        counters=[0]*10
        for v in actions:counters[v-1]+=1
        return int(win_from_fourth(target,tuple(counters),remaining))

    tables=[[index for _pair,index in opts] for opts in options]
    def selection(indices):
        return tuple(options[seat][indices[seat]][0][tables[seat][indices[seat]]]
                     for seat in range(6))
    def expectation():
        return sum(weight*winner(selection(indices))
                   for indices,weight in weighted)
    before=expectation()
    flips=0
    for _ in range(passes):
        for seat in range(6):
            gains=[0]*len(options[seat])
            for indices,weight in weighted:
                idx=indices[seat]
                pair,_reference=options[seat][idx]
                if pair[0]==pair[1]:continue
                slate=list(selection(indices))
                old=winner(tuple(slate))
                slate[seat]=pair[1-tables[seat][idx]]
                gains[idx]+=weight*(winner(tuple(slate))-old)
            for idx,gain in enumerate(gains):
                if gain>0:
                    tables[seat][idx]=1-tables[seat][idx]
                    flips+=1
    after=expectation()
    assert 0<=before<=after<=mass
    return (tuple({pair:pair[tables[seat][idx]]
                   for idx,(pair,_old) in enumerate(opts)}
                  for seat,opts in enumerate(options)),
            mass,(worlds,before,after,flips))


@dataclass(frozen=True)
class H155ReserveSix:
    mode:str="reserve_triple_near"
    cap:int=10000
    passes:int=2
    def __post_init__(self):
        if self.mode not in MODES or self.cap not in (2000,10000) or self.passes not in (1,2):
            raise ValueError("registered SIX physical posterior protocol only")

    def __call__(self,hand,target,history,player,rng):
        original=DuplicateReserveFanout(6,self.mode)(
            hand,target,history,player,rng)
        if len(history)!=3 or len(hand)!=2:
            return original
        tables,mass,info=reserve_six_plan(tuple(history),
                                          self.mode,self.cap,self.passes)
        if not tables:return original
        pair=tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("true SIX pair excluded by altered opening",
                                  self.mode,player,pair))
        action=tables[player][pair]
        if action not in hand:raise AssertionError("nonphysical SIX selection")
        return action


def cohort(start,n,audit=5):
    if n<2 or not 0<=audit<=n:raise ValueError("SIX development n>=2")
    arms={"champion":champion_standard(6)}
    for mode in MODES:
        arms[mode+"_anonymous"]=DuplicateReserveFanout(6,mode)
        arms[mode+"_corrected"]=H155ReserveSix(mode,10000,2)
    out={k:bytearray(n) for k in arms}
    stats=Counter()
    first={}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        histories={}
        for name,policy in arms.items():
            won,trace=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            out[name][i]=won;histories[name]=trace
            if i<audit or (name!="champion" and trace!=histories["champion"]):
                assert (independent_replay(hands,trace)>10)==won
                assert all(tuple(p for p,_v in moves)==(0,1,2,3,4,5)
                           for _t,moves,_a in trace)
        for mode in MODES:
            previous=histories[mode+"_anonymous"]
            updated=histories[mode+"_corrected"]
            assert previous[:3]==updated[:3]
            if len(previous)>3:
                tables,mass,info=reserve_six_plan(previous[:3],mode,10000,2)
                stats[(mode,"eligible")]+=int(bool(tables))
                stats[(mode,"skipped")]+=int(not bool(tables))
                if tables:
                    worlds,before,after,flips=info
                    assert 0<=before<=after<=mass
                    stats[(mode,"positive_expected")]+=int(after>before)
                    stats[(mode,"flips")]+=flips
                    if i<audit:
                        physical_remaining=[list(h) for h in hands]
                        for _t,moves,_a in previous[:3]:
                            for p,v in moves:physical_remaining[p].remove(v)
                        for seat in range(6):
                            pair=tuple(sorted(physical_remaining[seat]))
                            assert prior_play_compatible(
                                DuplicateReserveFanout(6,mode),
                                pair,previous[:3],seat)
                            assert pair in tables[seat]
                            assert dict(updated[3][1])[seat]==tables[seat][pair]
            if out[mode+"_corrected"][i] and not out["champion"][i]:
                first.setdefault(mode+"_rescue_vs_champion",seed)
            if out["champion"][i] and not out[mode+"_corrected"][i]:
                first.setdefault(mode+"_regression_vs_champion",seed)
        if (i+1)%50==0:
            print("H155_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in out.items()},flush=True)
    print("H155_SIX",start,n,
          "wins",{k:sum(v) for k,v in out.items()},
          "stats",{str(k):v for k,v in stats.items()},
          "witnesses",first,flush=True)
    for mode in MODES:
        for comparator in (mode+"_anonymous","champion"):
            r,l,delta,half=paired(out[mode+"_corrected"],
                                  out[comparator])
            print("H155_PAIRED",start,n,mode,"vs",comparator,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(delta,6),"half95_pp",round(half,6),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=5)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
