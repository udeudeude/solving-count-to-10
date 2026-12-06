"""H140: exact physical FOUR posterior for a CHANGED, legal H139 opening.

The inference reconstructs the ORIGINAL 8/8/7/7 physical hands consistent
with the actual, publicly committed H139 collision convention. Unlike the
historical H128 planner, it does not assume the original H110 opening.
The live team tables use only public history; each seat indexes its own pair.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h128_four_true_prior import compatible,subtract,weight_of_world,winner
from h139_coherent_collision_standard import CoherentCollisionStandard
from last_copy_shield_standard import paired
from standard_champions import champion_standard

MODES=("untouched","last","scarce")


@lru_cache(maxsize=256)
def self_consistent_four_plan(history,mode,passes=2):
    """Return (public contingent tables, exact expected old/new/mass/worlds).

    All initial-deal weights use the true uniformly shuffled *physical* deck
    and the changed public opening convention, not fictitious redealing of
    the residual six cards. Optimizing true expected payoff from a feasible
    initial codebook cannot lower true conditional expected success.
    """
    history=tuple(history)
    if mode not in MODES or len(history)!=6 or passes not in (1,2):
        raise ValueError("H140 needs six-round FOUR public history")
    if any(tuple(p for p,_v in moves)!=(0,1,2,3)
           for _before,moves,_after in history):
        raise ValueError("FOUR public actions must be attributable")
    shown=Counter(v for _before,moves,_after in history for _p,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise ValueError("impossible residual deck")
    baseline=CoherentCollisionStandard(4,mode)
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((v,) for v in range(1,11) if remaining[v-1])
    allowed=tuple(tuple(h for h in (pairs if seat<2 else singles)
                        if compatible(history,seat,h,baseline))
                  for seat in range(4))
    if any(not x for x in allowed):
        raise AssertionError("public changed opening excluded all private hands")
    worlds=[]
    for h0 in allowed[0]:
        left0=subtract(remaining,h0)
        for h1 in allowed[1]:
            left1=subtract(left0,h1)
            if left1 is None:continue
            for h2 in allowed[2]:
                left2=subtract(left1,h2)
                if left2 is None:continue
                for h3 in allowed[3]:
                    left3=subtract(left2,h3)
                    if left3 is None or any(left3):continue
                    hands=(h0,h1,h2,h3)
                    mass=weight_of_world(history,hands,remaining,"initial")
                    payoff=tuple(winner(history[-1][2],*hands,a,b)
                                 for a in h0 for b in h1)
                    assert len(payoff)==4 and mass>0
                    worlds.append((h0,h1,mass,payoff))
    if not worlds:
        raise AssertionError("changed opening incompatible with physical deal")
    types={seat:sorted({w[seat] for w in worlds}) for seat in (0,1)}
    actions={seat:{hand:hand.index(baseline(
        hand,history[-1][2],history,seat,Random(0)))
                   for hand in types[seat]} for seat in (0,1)}
    def score():
        return sum(weight*payoff[2*actions[0][h0]+actions[1][h1]]
                   for h0,h1,weight,payoff in worlds)
    before=score()
    by_hand={seat:defaultdict(list) for seat in (0,1)}
    for w in worlds:
        by_hand[0][w[0]].append(w)
        by_hand[1][w[1]].append(w)
    flips=0
    for _ in range(passes):
        for seat in (0,1):
            for hand in types[seat]:
                if hand[0]==hand[1]:continue
                scores=[0,0]
                for h0,h1,weight,payoff in by_hand[seat][hand]:
                    other=actions[1-seat][h1 if seat==0 else h0]
                    if seat==0:
                        scores[0]+=weight*payoff[other]
                        scores[1]+=weight*payoff[2+other]
                    else:
                        scores[0]+=weight*payoff[2*other]
                        scores[1]+=weight*payoff[2*other+1]
                old=actions[seat][hand]
                if scores[0]!=scores[1]:
                    better=int(scores[1]>scores[0])
                    if better!=old:
                        actions[seat][hand]=better
                        flips+=1
    after=score()
    mass=sum(wt for _h0,_h1,wt,_payoff in worlds)
    assert 0<=before<=after<=mass
    return ({seat:{hand:hand[idx] for hand,idx in actions[seat].items()}
             for seat in (0,1)},
            (before,after,mass,len(worlds),flips))


@dataclass(frozen=True)
class H140TrueOpeningFour:
    mode:str="last"
    passes:int=2
    def __post_init__(self):
        if self.mode not in MODES or self.passes not in (1,2):
            raise ValueError("registered H140 FOUR choices only")
    def __call__(self,hand,target,history,player,rng):
        base=CoherentCollisionStandard(4,self.mode)
        if len(history)!=6 or player not in (0,1) or len(hand)!=2:
            return base(hand,target,history,player,rng)
        tables,info=self_consistent_four_plan(tuple(history),
                                              self.mode,self.passes)
        pair=tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("true changed-opening physical pair omitted",
                                  self.mode,player,pair))
        pick=tables[player][pair]
        if pick not in hand:raise AssertionError("nonphysical H140 decision")
        return pick


def cohort(start,n,audit=4):
    if n<2 or not 0<=audit<=n:raise ValueError("n>=2 required")
    arms={"champion":champion_standard(4)}
    for mode in MODES:
        arms[mode+"_anonymous"]=CoherentCollisionStandard(4,mode)
        arms[mode+"_corrected"]=H140TrueOpeningFour(mode,2)
    results={k:bytearray(n) for k in arms}
    witnesses={}
    stats=Counter()
    for i in range(n):
        seed=start+i
        physical=deal(4,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            results[name][i]=won
            traces[name]=trace
            if i<audit or (name!="champion" and trace!=traces["champion"]):
                assert (independent_replay(physical,trace)>10)==won
                for r,(_t,moves,_a) in enumerate(trace):
                    assert tuple(p for p,_v in moves)==(
                        (0,1,2,3) if r<7 else (0,1))
        for mode in MODES:
            old=traces[mode+"_anonymous"]
            new=traces[mode+"_corrected"]
            assert old[:6]==new[:6],(mode,seed)
            if len(old)>6:
                tables,info=self_consistent_four_plan(
                    old[:6],mode,2)
                before,after,mass,worlds,flips=info
                assert 0<=before<=after<=mass
                stats[(mode,"eligible")]+=1
                stats[(mode,"sum_expected_gain_pp_times_1000000")]+=round(
                    1000000*100*(after-before)/mass)
                stats[(mode,"strict_expected_gain")]+=int(after>before)
                if i<audit:
                    left=[list(h) for h in physical]
                    for _t,moves,_a in old[:6]:
                        for seat,v in moves:left[seat].remove(v)
                    for seat in (0,1):
                        pair=tuple(sorted(left[seat]))
                        assert compatible(old[:6],seat,pair,
                                          CoherentCollisionStandard(4,mode))
                        assert pair in tables[seat]
                        assert dict(new[6][1])[seat]==tables[seat][pair]
            if results[mode+"_corrected"][i] and not results["champion"][i]:
                witnesses.setdefault(mode+"_rescue_vs_champion",seed)
            if results["champion"][i] and not results[mode+"_corrected"][i]:
                witnesses.setdefault(mode+"_regress_vs_champion",seed)
        if (i+1)%50==0:
            print("H140_PROGRESS",start,i+1,
                  {k:sum(x) for k,x in results.items()},flush=True)
    print("H140_FOUR",start,n,
          "wins",{k:sum(x) for k,x in results.items()},
          "stats",{str(k):v for k,v in stats.items()},
          "witnesses",witnesses,flush=True)
    for mode in MODES:
        for other in (mode+"_anonymous","champion"):
            r,l,d,h=paired(results[mode+"_corrected"],results[other])
            print("H140_PAIRED",start,n,mode,"vs",other,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return results


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=4)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
