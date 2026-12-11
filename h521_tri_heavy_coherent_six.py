"""H521 prospectively frozen original SIX full-game H519 tri-heavy opener.

Public posterior of remaining pair conditioned on every original-policy
first-three-round choice, not secretly copied H196 posterior.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal,play
from h519_tri_rank_safe_filler import private_move
from standard_champions import champion_standard,pre_h191_standard,pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

STARTS=(20410160000,20410161000)
GAMES=300
MODES=("H196","H521_weak","H521")
CAP=10000

@dataclass(frozen=True)
class H521Opening:
    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<6:
            raise ValueError("SIX own nonempty private hand required")
        if not history:
            if target!=1 or len(hand)!=5:
                raise AssertionError("SIX original opening requires five cards and target one")
            return private_move(hand,seat,6,"tri_heavy")[0]
        if len(history)<3:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)

@lru_cache(maxsize=192)
def h521_plan(public):
    if len(public)!=3:
        raise ValueError("SIX public first three rows required")
    return exact_public_team_plan_six(tuple(public),CAP,2,"best",
                                      "h521_tri_heavy","initial","portfolio")

@dataclass(frozen=True)
class H521CoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        opening=H521Opening()
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,info=h521_plan(tuple(history))
        if not tables:
            return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H521 conditioned public support lacks private pair",
                                  seat,own,info))
        if not 0<=info[1]<=info[2]<=mass:
            raise AssertionError("H521 posterior optimization monotonicity violated")
        card=tables[seat][own]
        assert card in hand
        return card

def exact_p(r,d):
    n=r+d
    return min(1.,2*sum(comb(n,i) for i in range(min(r,d)+1))/2**n) if n else 1.

def first_score(hist):
    shown=Counter(v for _seat,v in hist[0][1])
    target=hist[0][2]
    return {
        "rank1_unique":int(target>=2),
        "through3":int(target>=4),
        "through4":int(target>=5),
        "public_first_row_death":int(any(shown[v]==3 for v in range(target,11))),
    }

def trial(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("only two frozen SIX original development cohorts")
    flags={m:bytearray(games) for m in MODES}
    stats=Counter()
    examples={}
    for i in range(games):
        seed=start+i
        original=deal(6,Random(seed))
        assert tuple(map(len,original))==(5,)*6
        assert Counter(r for h in original for r in h)==Counter({
            r:3 for r in range(1,11)})
        outcomes={};histories={}
        policies={"H196":champion_standard(6),
                  "H521_weak":H521Opening(),
                  "H521":H521CoherentSix()}
        for mode in MODES:
            won,hist=play(original,policies[mode],Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            assert won or len(hist)==5
            assert len(hist)<=5
            assert all(tuple(seat for seat,_ in row)==tuple(range(6))
                       for _before,row,_after in hist)
            if i<audit:
                assert (independent_replay(original,hist)>10)==won
            flags[mode][i]=int(won)
            outcomes[mode],histories[mode]=won,hist
            score=first_score(hist)
            for k,v in score.items():
                stats[mode+"_"+k]+=v
        assert histories["H521"][:3]==histories["H521_weak"][:3]
        for base in ("H196","H521_weak"):
            if outcomes["H521"] and not outcomes[base]:
                stats["H521_rescue_vs_"+base]+=1
                examples.setdefault("rescue_vs_"+base,seed)
            if outcomes[base] and not outcomes["H521"]:
                stats["H521_regress_vs_"+base]+=1
                examples.setdefault("regression_vs_"+base,seed)
        if len(histories["H521"])>3:
            public=tuple(histories["H521"][:3])
            tables,mass,info=h521_plan(public)
            stats["eligible_exact_posterior"]+=int(bool(tables))
            stats["capped_exact_posterior"]+=int(not tables and info[0]>CAP)
            stats["posterior_strict_gain"]+=int(bool(tables) and info[2]>info[1])
            if tables and i<audit:
                leftovers=[list(h) for h in original]
                for _before,row,_after in public:
                    for seat,card in row:
                        leftovers[seat].remove(card)
                for seat,h in enumerate(leftovers):
                    own=tuple(sorted(h))
                    assert len(own)==2
                    assert prior_play_compatible(H521Opening(),own,public,seat)
                    assert own in tables[seat]
                    assert dict(histories["H521"][3][1])[seat]==tables[seat][own]
        if (i+1)%50==0:
            print("H521_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in flags.items()},flush=True)
    paired={}
    for base in ("H196","H521_weak"):
        rescue=sum(a==1 and b==0 for a,b in zip(flags["H521"],flags[base]))
        regress=sum(a==0 and b==1 for a,b in zip(flags["H521"],flags[base]))
        paired[base]={"rescues":rescue,"regressions":regress,
                      "exact_two_sided_p":exact_p(rescue,regress)}
        assert rescue==stats["H521_rescue_vs_"+base]
        assert regress==stats["H521_regress_vs_"+base]
    result={"experiment":"H521","players":6,"games":games,"start":start,
            "wins":{m:sum(v) for m,v in flags.items()},"paired":paired,
            "stats":dict(stats),"examples":examples,
            "all_original_games_independently_replayed":audit==games,
            "full_game":True,"original_deck":True,
            "no_championship_holdouts_used":True,
            "flags_hex":{m:bytes(v).hex() for m,v in flags.items()}}
    print("H521_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=300)
    ap.add_argument("--audit",type=int,default=300)
    a=ap.parse_args()
    trial(a.start,a.games,a.audit)
