"""H405: SIX source-coherent cap-only local fallback alternatives.

Leave ALL H196 openings and exact fitted original-physical posterior
decisions intact. Change the fourth-round action ONLY when its published
exact world enumerator reports >10000 possible original 30-card deals.
The new alternative rules use ONLY the acting agent's own remaining
cards and the shared attributable public history, no other hidden cards.
"""
import argparse,json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from h196_bidirectional_six import H196BidirectionalSix
from h375_terminal_ownership_standard import terminal_choice
from final_round_reservation import independent_replay
from game import deal,play

STARTS=(20404700000,20404710000)
GAMES=300
CAP=10000
MODES=("min","frontier","owned","opposite")

@dataclass(frozen=True)
class H405Six:
    mode:str
    def __post_init__(self):
        if self.mode not in MODES:raise ValueError("unregistered capped SIX fallback")
    def __call__(self,hand,target,history,seat,rng):
        base=H196BidirectionalSix()
        if len(history)!=3 or len(hand)!=2:
            return base(hand,target,history,seat,rng)
        tables,mass,stats=exact_public_team_plan_six(
            tuple(history),CAP,2,"best","h116","initial","portfolio")
        if tables or stats[0]<=CAP:
            return base(hand,target,history,seat,rng)
        assert not mass and stats[0]>CAP
        if self.mode=="opposite":
            selected=base(hand,target,history,seat,rng)
            candidates=sorted(hand)
            return candidates[0] if selected==candidates[-1] else candidates[-1]
        if self.mode=="min":return min(hand)
        return terminal_choice(6,hand,target,history,seat,self.mode)

def paired(a,b):
    r=sum(x and not y for x,y in zip(a,b))
    g=sum(y and not x for x,y in zip(a,b))
    m=r+g
    p=min(1.,2*sum(comb(m,k) for k in range(min(r,g)+1))/2**m) if m else 1.
    return dict(rescues=r,regressions=g,delta_pp=100*(r-g)/len(a),p_two_sided=p)

def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("H405 disjoint original SIX cohorts only")
    names=("H196",)+MODES
    flags={name:bytearray(games) for name in names}
    counts=Counter()
    witnesses={}
    for i in range(games):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        assert Counter(v for h in hands for v in h)==Counter({
            v:3 for v in range(1,11)})
        trace={}
        for name in names:
            policy=H196BidirectionalSix() if name=="H196" else H405Six(name)
            won,h=play(hands,policy,Random(seed+10000000),
                       cards_per_turn=1,trace=True)
            flags[name][i]=int(won)
            trace[name]=h
            assert len(h)<=5 and (won or len(h)==5)
            assert all(tuple(s for s,_v in row)==(0,1,2,3,4,5)
                       for _t,row,_a in h)
            if i<audit:assert (independent_replay(hands,h)>10)==won
        old=trace["H196"]
        for name in MODES:
            assert old[:3]==trace[name][:3]
        if len(old)>3:
            tables,mass,meta=exact_public_team_plan_six(
                tuple(old[:3]),CAP,2,"best","h116","initial","portfolio")
            capped=not tables and meta[0]>CAP
        else:capped=False
        counts["capped_prefixes"]+=int(capped)
        for name in MODES:
            alternative=trace[name]
            if not capped:
                assert alternative==old,(seed,name,"unexpected changed noncap")
            if alternative!=old:
                assert capped
                counts[name+"_changed_transcript"]+=1
                witnesses.setdefault(name+"_changed",seed)
            if flags[name][i] and not flags["H196"][i]:
                counts[name+"_rescues"]+=1
                witnesses.setdefault(name+"_rescue",seed)
            if flags["H196"][i] and not flags[name][i]:
                counts[name+"_regressions"]+=1
                witnesses.setdefault(name+"_regression",seed)
        if (i+1)%50==0:print("H405_PROGRESS",start,i+1,flush=True)
    out=dict(experiment="H405",players=6,start=start,games=games,
        true_physical_30_card_and_five_full_rounds=True,
        all_original_complete_games_independently_replayed=(audit==games),
        original_H196_opening_unchanged=True,
        new_decisions_only_on_public_overcap_states=True,
        wins={name:sum(v) for name,v in flags.items()},
        flags_hex={name:bytes(v).hex() for name,v in flags.items()},
        paired_vs_H196={name:paired(flags[name],flags["H196"]) for name in MODES},
        mechanism_counts=dict(counts),first_witnesses=witnesses,
        caveat="Exploratory SIX original-deck source. Posterior same as H196 whenever eligible; otherwise only PUBLIC cap and own-hand deterministic alternatives. No holdouts or champion promotion.")
    print("H405_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
