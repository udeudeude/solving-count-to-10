"""H384: ORIGINAL-physical-deal-conditioned FOUR Bayesian posterior under
a genuinely altered penultimate private time-slot saturation certificate.

All live actions see own cards, public attributable history, seat, and RNG;
offline source checker may inspect opponent cards strictly for verification.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible,subtract,weight_of_world,winner
from h262_public_ten_mutex import H262Opening
from h382_rank_slot_certificate_standard import saturated_forced
from standard_champions import champion_standard, pre_h395_four

STARTS=(20402400000,20402410000)
GAMES=300


@dataclass(frozen=True)
class H384Opening:
    """Exact H262 early code, with ONE new privately forced round-six choice."""
    def __call__(self,hand,target,history,seat,rng):
        proposed=H262Opening()(hand,target,history,seat,rng)
        if len(history)==5 and target<=10:
            mandatory=saturated_forced(hand,target,history,4)
            if mandatory is not None:
                return mandatory
        return proposed


@lru_cache(maxsize=256)
def h384_plan(public):
    """H262 exact physical posterior rebuilt for H384, not transplanted.

    Publicly attributed six rows have residual 2,2,1,1.
    Enumerate ORIGINAL 8/8/7/7 private hand likelihood (H128 weights)
    conditional on every historical H384Opening action. No actual residual
    opponent hands passed to the planner.
    """
    public=tuple(public)
    if len(public)!=6 or any(tuple(s for s,_v in moves)!=(0,1,2,3)
                             for _t,moves,_u in public):
        raise ValueError("six full attributable FOUR rounds required")
    used=Counter(r for _t,moves,_u in public for _s,r in moves)
    remaining=tuple(3-used[r] for r in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise ValueError("not an original 30-card FOUR residual")
    opening=H384Opening()
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((r,) for r in range(1,11) if remaining[r-1])
    supports=tuple(tuple(h for h in (pairs if seat<2 else singles)
                         if compatible(public,seat,h,opening))
                   for seat in range(4))
    if any(not h for h in supports):
        raise AssertionError("H384 exact public posterior has empty seat support")
    worlds=[]
    for h0 in supports[0]:
        r0=subtract(remaining,h0)
        for h1 in supports[1]:
            r1=subtract(r0,h1)
            if r1 is None:
                continue
            for h2 in supports[2]:
                r2=subtract(r1,h2)
                if r2 is None:
                    continue
                for h3 in supports[3]:
                    r3=subtract(r2,h3)
                    if r3 is None or any(r3):
                        continue
                    hands=(h0,h1,h2,h3)
                    weight=weight_of_world(public,hands,remaining,"initial")
                    payoff=tuple(winner(public[-1][2],*hands,a,b)
                                 for a in h0 for b in h1)
                    assert weight>0 and len(payoff)==4
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("no original physical H384 deal compatible")
    types={s:sorted({w[s] for w in worlds}) for s in (0,1)}
    grouped={s:defaultdict(list) for s in (0,1)}
    for w in worlds:
        grouped[0][w[0]].append(w)
        grouped[1][w[1]].append(w)
    def initialize(label):
        mask={"low":(0,0),"high":(1,1),
              "low_high":(0,1),"high_low":(1,0)}[label]
        return {s:{h:mask[s] for h in types[s]} for s in (0,1)}
    def score(actions):
        return sum(wt*payoff[2*actions[0][h0]+actions[1][h1]]
                   for h0,h1,wt,payoff in worlds)
    def improve(actions,order):
        for _iteration in range(4):
            swaps=0
            for seat in order:
                for hand in types[seat]:
                    if hand[0]==hand[1]:
                        continue
                    choices=[0,0]
                    for h0,h1,wt,payoff in grouped[seat][hand]:
                        other=actions[1-seat][h1 if seat==0 else h0]
                        for act in (0,1):
                            key=2*act+other if seat==0 else 2*other+act
                            choices[act]+=wt*payoff[key]
                    if choices[0]!=choices[1]:
                        new=int(choices[1]>choices[0])
                        swaps+=int(actions[seat][hand]!=new)
                        actions[seat][hand]=new
            if swaps==0:
                break
        return actions
    best=initialize("low")
    best_score=score(best)
    for label in ("low","high","low_high","high_low"):
        for order in ((0,1),(1,0)):
            candidate=improve(initialize(label),order)
            value=score(candidate)
            if value>best_score:
                best,best_score=candidate,value
    mass=sum(w[2] for w in worlds)
    assert 0<=best_score<=mass
    return ({s:{h:h[best[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score))


@dataclass(frozen=True)
class H384CoherentFour:
    terminal: str = "bayes"

    def __post_init__(self):
        if self.terminal not in ("bayes","min"):
            raise ValueError("frozen terminal modes only")

    def __call__(self,hand,target,history,seat,rng):
        if len(history)<6:
            return H384Opening()(hand,target,history,seat,rng)
        if self.terminal=="min":
            return min(hand)
        if len(hand)==1:
            return hand[0]
        assert seat in (0,1) and len(hand)==2
        tables,_stats=h384_plan(tuple(history))
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("incorrect original-deal-conditioned own support",
                                  seat,own))
        chosen=tables[seat][own]
        assert chosen in hand
        return chosen


def compare(a,b):
    assert len(a)==len(b) and len(a)>1
    r=sum(x and not y for x,y in zip(a,b))
    l=sum(y and not x for x,y in zip(a,b))
    n=len(a)
    d=(r-l)/n
    variance=((r+l)/n-d*d)*n/(n-1)
    m=r+l
    p=min(1.,2*sum(comb(m,k) for k in range(min(r,l)+1))/2**m) if m else 1.
    return dict(rescues=r,regressions=l,delta_pp=100*d,
                approx_half95_pp=196*max(0.,variance/n)**.5,
                exact_p_two_sided=p)


def residual(original,public):
    hands=[list(h) for h in original]
    for _t,moves,_u in public:
        for seat,value in moves:
            hands[seat].remove(value)
    return tuple(tuple(sorted(h)) for h in hands)


def cohort(start,games=300,audit=300):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("only two registered FOUR original development blocks")
    policies={"H262":pre_h395_four(),
              "H384_bayes":H384CoherentFour("bayes"),
              "H384_min":H384CoherentFour("min")}
    flags={x:bytearray(games) for x in policies}
    stats=Counter()
    witnesses={}
    for k in range(games):
        seed=start+k
        original=deal(4,Random(seed))
        assert tuple(map(len,original))==(8,8,7,7)
        assert Counter(r for h in original for r in h)==Counter({
            r:3 for r in range(1,11)})
        histories={}
        for name,policy in policies.items():
            won,hist=play(original,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            assert len(hist)<=7
            if not won:
                assert len(hist)==7
            flags[name][k]=int(won)
            histories[name]=hist
            if k<audit:
                assert (independent_replay(original,hist)>10)==won
                for _t,moves,_u in hist:
                    assert tuple(p for p,_v in moves)==(0,1,2,3)
        old=histories["H262"]
        new=histories["H384_bayes"]
        assert new[:min(5,len(new))]==old[:min(5,len(new))]
        assert new[:min(6,len(new))]==histories["H384_min"][:min(6,len(new))]
        stats["first_six_changed"]+=int(old[:6]!=new[:6])
        if old[:6]!=new[:6]:
            witnesses.setdefault("first_changed_opening",seed)
            # The old round-six play differed for a mathematically forced
            # monopoly seat; old success is impossible at FIRST difference.
            assert not flags["H262"][k],("certified early change in win",seed)
            pfx=old[:5]
            before=old[5][0]
            remainder=residual(original,pfx)
            for seat,normal in old[5][1]:
                changed=dict(new[5][1])[seat]
                if changed!=normal:
                    mandatory=saturated_forced(remainder[seat],before,pfx,4)
                    assert mandatory==changed and mandatory!=normal
                    stats["early_certified_actions"]+=1
        if len(new)>=6 and new[5][2]<=10:
            r=residual(original,new[:6])
            tables,info=h384_plan(tuple(new[:6]))
            assert 0<info[0] and 0<info[1] and 0<=info[2]<=info[1]
            for seat in (0,1):
                own=r[seat]
                assert own in tables[seat]
                assert compatible(new[:6],seat,own,H384Opening())
            stats["correct_posterior_eligible"]+=1
            stats["posterior_worlds_total"]+=info[0]
        for name in ("H384_bayes","H384_min"):
            if flags[name][k] and not flags["H262"][k]:
                witnesses.setdefault(name+"_rescue",seed)
            if flags["H262"][k] and not flags[name][k]:
                witnesses.setdefault(name+"_regression",seed)
        if (k+1)%100==0:
            print("H384_PROGRESS",start,k+1,flush=True)
    result=dict(experiment="H384",players=4,start=start,games=games,
        original_complete_deals=True,source_independent_replay=(audit==games),
        qualified={"wins":sum(flags["H262"]),"flags_hex":bytes(flags["H262"]).hex()},
        policies={name:dict(wins=sum(flags[name]),
                            flags_hex=bytes(flags[name]).hex(),
                            paired_vs_H262=compare(flags[name],flags["H262"]))
                  for name in ("H384_bayes","H384_min")},
        mechanism=dict(stats),witnesses=witnesses,
        caveat="FOUR-only new correctly conditioned original prior, not an automatic no-regression theorem for final team plan; no untouched holdouts")
    print("H384_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    ap.add_argument("--audit",type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.games,a.audit)
