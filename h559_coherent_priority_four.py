"""H559 FOUR standard: coherent full-game response after H558 private priority first row.

Frozen two 300-game original physical DEVELOPMENT cohorts. Policy calls see only
own residual hand, public attributable history, acting seat and random source.
The exact final-round posterior regenerates hypothetical FULL original hands
under this changed first-row policy. No champion H384 posterior transplantation.
No untouched championship holdouts consumed, no THREE optimization.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from random import Random
import argparse
import json

from game import deal,play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h384_early_slot_coherent_four import H384Opening
from h558_private_priority_validation import priority_pick
from standard_champions import champion_standard

STARTS=(20413800000,20413900000)
GAMES=300
MODES=("H384","H559_weak","H559_coherent")

@dataclass(frozen=True)
class H559Opening:
    def __call__(self,hand,target,history,seat,rng):
        if not history:
            if target!=1 or len(hand) not in (7,8):
                raise AssertionError("H559 requires first original FOUR row")
            return priority_pick(hand,seat,4)
        return H384Opening()(hand,target,history,seat,rng)

@lru_cache(maxsize=256)
def h559_plan(public):
    """Exact H559-policy-conditioned FINAL-ROW original-deck FOUR table.

    Hypothetical histories are generated from H559Opening, NEVER the actual
    opponents' unknown hands. ORIGINAL initial-card prior is reconstructed.
    The private type table is common ex ante but only own type is consulted.
    """
    public=tuple(public)
    if len(public)!=6 or any(tuple(s for s,_v in moves)!=(0,1,2,3)
                             for _t,moves,_u in public):
        raise ValueError("six public original FOUR rows required")
    used=Counter(r for _t,moves,_u in public for _s,r in moves)
    remaining=tuple(3-used[r] for r in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise ValueError("invalid publicly attributable physical residual")
    reference=H559Opening()
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((r,) for r in range(1,11) if remaining[r-1])
    supports=tuple(tuple(h for h in (pairs if seat<2 else singles)
                         if compatible(public,seat,h,reference))
                   for seat in range(4))
    if any(not s for s in supports):
        raise AssertionError("empty changed-policy public support")
    worlds=[]
    for h0 in supports[0]:
        r0=subtract(remaining,h0)
        for h1 in supports[1]:
            r1=subtract(r0,h1)
            if r1 is None:continue
            for h2 in supports[2]:
                r2=subtract(r1,h2)
                if r2 is None:continue
                for h3 in supports[3]:
                    r3=subtract(r2,h3)
                    if r3 is None or any(r3):continue
                    hands=(h0,h1,h2,h3)
                    weight=weight_of_world(public,hands,remaining,"initial")
                    payoff=tuple(winner(public[-1][2],*hands,a,b)
                                 for a in h0 for b in h1)
                    assert weight>0 and len(payoff)==4
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("empty changed H559 original-physical posterior")
    types={s:sorted({w[s] for w in worlds}) for s in (0,1)}
    grouped={s:defaultdict(list) for s in (0,1)}
    for world in worlds:
        grouped[0][world[0]].append(world)
        grouped[1][world[1]].append(world)

    def initialize(label):
        default={"low":(0,0),"high":(1,1),
                 "low_high":(0,1),"high_low":(1,0)}[label]
        return {s:{hand:default[s] for hand in types[s]} for s in (0,1)}
    def score(actions):
        return sum(weight*payoff[2*actions[0][h0]+actions[1][h1]]
                   for h0,h1,weight,payoff in worlds)
    def improve(actions,order):
        for _step in range(4):
            flips=0
            for seat in order:
                for hand in types[seat]:
                    if hand[0]==hand[1]:continue
                    choices=[0,0]
                    for h0,h1,weight,payoff in grouped[seat][hand]:
                        other=actions[1-seat][h1 if seat==0 else h0]
                        for action in (0,1):
                            idx=2*action+other if seat==0 else 2*other+action
                            choices[action]+=weight*payoff[idx]
                    if choices[0]!=choices[1]:
                        change=int(choices[1]>choices[0])
                        flips+=int(actions[seat][hand]!=change)
                        actions[seat][hand]=change
            if flips==0:break
        return actions
    best=initialize("low")
    best_score=score(best)
    for label in ("low","high","low_high","high_low"):
        for order in ((0,1),(1,0)):
            candidate=improve(initialize(label),order)
            value=score(candidate)
            if value>best_score:
                best,best_score=candidate,value
    mass=sum(world[2] for world in worlds)
    assert 0<=best_score<=mass
    return ({s:{h:h[best[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score))

@dataclass(frozen=True)
class H559CoherentFour:
    terminal: str = "bayes"
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<6:
            return H559Opening()(hand,target,history,seat,rng)
        if self.terminal=="min":
            return min(hand)
        if self.terminal!="bayes":
            raise ValueError("frozen H559 suffix only")
        if len(hand)==1:
            return hand[0]
        assert seat in (0,1) and len(hand)==2
        tables,details=h559_plan(tuple(history))
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H559 original physical changed-policy posterior omitted own hand",
                                  seat,own,details))
        value=tables[seat][own]
        assert value in hand
        return value

def paired(a,b):
    rescue=sum(x and not y for x,y in zip(a,b))
    regression=sum(y and not x for x,y in zip(a,b))
    m=rescue+regression
    return {"rescues":rescue,"regressions":regression,
            "exact_two_sided_p":min(1.,2*sum(comb(m,i) for i in range(min(rescue,regression)+1))/2**m) if m else 1.}

def trial(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 1<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("only frozen two independent 300-game original FOUR cohorts")
    flags={name:bytearray(games) for name in MODES}
    first={name:Counter() for name in MODES}
    examples={}
    for i in range(games):
        seed=start+i
        original=deal(4,Random(seed))
        assert tuple(map(len,original))==(8,8,7,7)
        assert Counter(r for h in original for r in h)==Counter({r:3 for r in range(1,11)})
        policies={"H384":champion_standard(4),
                  "H559_weak":H559CoherentFour("min"),
                  "H559_coherent":H559CoherentFour("bayes")}
        traces={}
        for name,policy in policies.items():
            won,history=play(original,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            if not won:assert len(history)==7
            assert len(history)<=7
            assert all(tuple(s for s,_v in moves)==(0,1,2,3)
                       for _t,moves,_u in history)
            if i<audit:
                assert (independent_replay(original,history)>10)==won
            flags[name][i]=int(won)
            traces[name]=history
            plays=Counter(v for _s,v in history[0][1])
            first[name]["through4"]+=int(history[0][2]>=5)
            first[name]["fatal"]+=int(any(plays[r]==3 for r in range(history[0][2],11)))
        assert traces["H559_weak"][:6]==traces["H559_coherent"][:6]
        if flags["H559_coherent"][i]!=flags["H384"][i]:
            tag="rescue" if flags["H559_coherent"][i] else "regression"
            examples.setdefault(tag,seed)
        if (i+1)%50==0:
            print("H559_PROGRESS",start,i+1,flush=True)
    out={"n":4,"start":start,"games":games,"original_physical":True,
         "one_card_seven_rows":True,"changed_policy_conditioned_final_posterior":True,
         "wins":{name:sum(v) for name,v in flags.items()},
         "flags_hex":{name:bytes(v).hex() for name,v in flags.items()},
         "first_row":{name:dict(c) for name,c in first.items()},
         "paired_vs_H384":paired(flags["H559_coherent"],flags["H384"]),
         "paired_vs_weak":paired(flags["H559_coherent"],flags["H559_weak"]),
         "witnesses":examples,"no_virgin_holdouts":True}
    print("H559_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True,choices=STARTS)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    args=p.parse_args()
    trial(args.start,args.games,args.audit)
