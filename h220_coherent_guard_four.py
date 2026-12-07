"""H220: posterior-coherent, original-deal FOUR terminal for H219 protected opening.

H189's original-deal likelihood CANNOT be transplanted to a changed opening.
Every hypothetical hand is independently screened through the changed H219
policy. The actual acting seat sees own hand and public attributed history.
"""
import argparse
from collections import Counter,defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible,subtract,weight_of_world,winner
from h189_count_four import H189CountFour
from h219_last_copy_guard import LastCopyGuard
from h202_zero_claim_rescue_standard import paired_p

MODE="obsolete_only"
SEEDS=(1411400000,1412400000)
COUNT=400


@lru_cache(maxsize=192)
def h220_plan(public):
    """Return public seat-indexed private-pair tables, exact posterior diagnostics.

    Original four-hand 8/8/7/7 weights; changed H219 policy is used to
    reconstruct ALL publicly consistent hypothetical initial private cards.
    Includes four extreme joint codebook starts and both imaginary update
    orders; returns max conditional expected score, not an omniscient policy.
    """
    public=tuple(public)
    if len(public)!=6 or any(tuple(p for p,_v in moves)!=(0,1,2,3)
                              for _before,moves,_after in public):
        raise ValueError("H220 requires exactly six attributed FOUR rounds")
    shown=Counter(v for _before,moves,_after in public for _p,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise ValueError("not original legal six-card terminal pool")
    reference=LastCopyGuard(4,MODE)
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((v,) for v in range(1,11) if remaining[v-1])
    allowed=tuple(tuple(h for h in (pairs if seat<2 else singles)
                        if compatible(public,seat,h,reference))
                  for seat in range(4))
    if any(not x for x in allowed):
        raise AssertionError("zero initial-private support in H220 model")
    worlds=[]
    for h0 in allowed[0]:
        left0=subtract(remaining,h0)
        for h1 in allowed[1]:
            left1=subtract(left0,h1)
            if left1 is None:
                continue
            for h2 in allowed[2]:
                left2=subtract(left1,h2)
                if left2 is None:
                    continue
                for h3 in allowed[3]:
                    left3=subtract(left2,h3)
                    if left3 is None or any(left3):
                        continue
                    hands=(h0,h1,h2,h3)
                    wt=weight_of_world(public,hands,remaining,"initial")
                    pay=tuple(winner(public[-1][2],*hands,a,b)
                              for a in h0 for b in h1)
                    if wt<=0 or len(pay)!=4:
                        raise AssertionError("invalid original initial-deal weight")
                    worlds.append((h0,h1,wt,pay))
    if not worlds:
        raise AssertionError("no H220 original-physical worlds")
    types={seat:sorted({w[seat] for w in worlds}) for seat in (0,1)}
    by_hand={seat:defaultdict(list) for seat in (0,1)}
    for w in worlds:
        by_hand[0][w[0]].append(w)
        by_hand[1][w[1]].append(w)
    def score(actions):
        return sum(wt*pay[2*actions[0][h0]+actions[1][h1]]
                   for h0,h1,wt,pay in worlds)
    def start_actions(name):
        a=(0,0) if name=="low" else (1,1) if name=="high" else (
           (0,1) if name=="low_high" else (1,0))
        return {s:{h:a[s] for h in types[s]} for s in (0,1)}
    def improve(actions,order):
        for _sweep in range(4):
            changes=0
            for seat in order:
                for hand in types[seat]:
                    if hand[0]==hand[1]:
                        continue
                    scores=[0,0]
                    for h0,h1,wt,pay in by_hand[seat][hand]:
                        other=actions[1-seat][h1 if seat==0 else h0]
                        if seat==0:
                            scores[0]+=wt*pay[other]
                            scores[1]+=wt*pay[2+other]
                        else:
                            scores[0]+=wt*pay[2*other]
                            scores[1]+=wt*pay[2*other+1]
                    current=actions[seat][hand]
                    if scores[0]!=scores[1]:
                        selected=int(scores[1]>scores[0])
                        if current!=selected:
                            actions[seat][hand]=selected
                            changes+=1
            if changes==0:
                break
        return actions
    initial=score(start_actions("low"))
    best=initial
    best_actions=start_actions("low")
    best_name="low"
    for name in ("low","high","low_high","high_low"):
        for order in ((0,1),(1,0)):
            actions=improve(start_actions(name),order)
            value=score(actions)
            if value>best:
                best=value
                best_name=name+"_order"+str(order[0])
                best_actions=actions
    mass=sum(w[2] for w in worlds)
    if not 0<=initial<=best<=mass:
        raise AssertionError("H220 posterior score dominance")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]}
             for s in (0,1)},
            (len(worlds),mass,initial,best,best_name))


@dataclass(frozen=True)
class H220CoherentFour:
    def __call__(self,hand,target,history,seat,rng):
        if len(history)!=6 or seat not in (0,1) or len(hand)!=2:
            return LastCopyGuard(4,MODE)(hand,target,history,seat,rng)
        tables,_info=h220_plan(tuple(history))
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H220 actual own pair excluded",seat,own))
        action=tables[seat][own]
        if action not in hand:
            raise AssertionError("H220 nonphysical action")
        return action


def cohort(start,count=COUNT,audit=10):
    if start not in SEEDS or not 2<=count<=COUNT or not 0<=audit<=count:
        raise ValueError("only two frozen untouched FOUR development blocks")
    policies={"H189":H189CountFour("count_rotate_certificate",2),
              "H220_coherent":H220CoherentFour()}
    results={name:bytearray(count) for name in policies}
    strict=0
    changed=0
    witnesses={}
    for k in range(count):
        seed=start+k
        physical=deal(4,Random(seed))
        if tuple(map(len,physical))!=(8,8,7,7):
            raise AssertionError("nonoriginal FOUR 8/8/7/7")
        traces={}
        for name,policy in policies.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            traces[name]=trace
            results[name][k]=int(won)
            if (independent_replay(physical,trace)>10)!=won:
                raise AssertionError(("independent source replay mismatch",name,seed))
            for rnd,(_before,moves,_after) in enumerate(trace):
                expected=(0,1,2,3) if rnd<7 else (0,1)
                if tuple(p for p,_v in moves)!=expected:
                    raise AssertionError(("one card per active seat",name,seed,rnd))
        changed+=int(traces["H189"][:6]!=traces["H220_coherent"][:6])
        if len(traces["H220_coherent"])>6:
            public=traces["H220_coherent"][:6]
            tables,(worlds,mass,old,best,start_name)=h220_plan(public)
            if not worlds or not 0<=old<=best<=mass:
                raise AssertionError(("posterior score proof broken",seed))
            strict+=int(best>old)
            if k<audit:
                left=[list(h) for h in physical]
                for _before,moves,_after in public:
                    for s,v in moves:
                        left[s].remove(v)
                for s in (0,1):
                    pair=tuple(sorted(left[s]))
                    if pair not in tables[s] or dict(traces["H220_coherent"][6][1])[s]!=tables[s][pair]:
                        raise AssertionError(("actual private pair excluded",seed,s,pair))
        if results["H220_coherent"][k] and not results["H189"][k]:
            witnesses.setdefault("rescue",seed)
        if results["H189"][k] and not results["H220_coherent"][k]:
            witnesses.setdefault("regression",seed)
        if (k+1)%100==0:
            print("H220_PROGRESS",start,k+1,{n:sum(x) for n,x in results.items()},flush=True)
    r=sum(int(b and not a) for a,b in zip(results["H189"],results["H220_coherent"]))
    l=sum(int(a and not b) for a,b in zip(results["H189"],results["H220_coherent"]))
    print("H220_COMPLETE",start,count,"actual_wins",{n:sum(x) for n,x in results.items()},
          "rescues",r,"regressions",l,"delta_pp",100*(r-l)/count,
          "exact_paired_p",paired_p(r,l),"changed_openings",changed,
          "strict_posterior_improvements",strict,"witnesses",witnesses,flush=True)
    return results


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("count",nargs="?",type=int,default=COUNT)
    x=p.parse_args()
    cohort(x.start,x.count)
