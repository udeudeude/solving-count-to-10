"""H394: legal private shadow-incumbent FOUR strategy, with pointwise win safety.

At original H262 victories no H384 early certificate can diverge, and each
final decision seat privately knows it was itself unchanged. Thus it uses the
EXACT incumbent H262 prescription on its true H262 public prefix. On changed
prefixes H262's response is merely a fixed fallback codebook, NOT a Bayesian
posterior for H394; H384's correct-opening posterior handles unsupported cases.
No actual opposing hand ever enters a playing policy.
"""
import argparse
import json
from dataclasses import dataclass
from collections import Counter
from math import comb
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h262_public_ten_mutex import H262Opening,h262_plan,H262CoherentFour
from h384_early_slot_coherent_four import H384Opening,H384CoherentFour
from h384_early_slot_coherent_four import h384_plan

STARTS=(20403200000,20403210000)
GAMES=500

def shadow_choice(hand,target,history,seat):
    if len(history)!=6 or seat not in (0,1) or len(hand)!=2:
        raise ValueError("FOUR terminal decision seat and 6 attributed rows required")
    public=tuple(history)
    own6=dict(public[5][1])[seat]
    prior_hand=tuple(sorted(tuple(hand)+(own6,)))
    h262_six=H262Opening()(prior_hand,public[5][0],public[:5],seat,Random(0))
    own=tuple(sorted(hand))
    if h262_six==own6:
        # H262's original posterior MAY be incompatible with the OTHER seats'
        # changed H384 actions. Only use H262 instructions when supported.
        try:
            tables,_info=h262_plan(public)
        except AssertionError as err:
            if str(err) not in (
                "H262 empty original-deck private support",
                "H262 no possible original dealt hands"):
                raise
        else:
            if own in tables[seat]:
                choice=tables[seat][own]
                assert choice in hand
                return choice,"incumbent"
    table,_info=h384_plan(public)
    if own not in table[seat]:
        raise AssertionError(("H394 actual own pair absent from new opening prior",
                              seat,own))
    choice=table[seat][own]
    assert choice in hand
    return choice,"new_coherent"


@dataclass(frozen=True)
class H394ShadowFour:
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<6:
            return H384Opening()(hand,target,history,seat,rng)
        if len(hand)==1:
            return hand[0]
        assert len(hand)==2 and seat in (0,1)
        return shadow_choice(hand,target,history,seat)[0]


def compare(a,b):
    if len(a)!=len(b) or len(a)<2:
        raise ValueError("matched original flags required")
    n=len(a)
    r=sum(x and not y for x,y in zip(a,b))
    g=sum(y and not x for x,y in zip(a,b))
    d=(r-g)/n
    var=((r+g)/n-d*d)*n/(n-1)
    m=r+g
    p=(min(1.,2*sum(comb(m,j) for j in range(min(r,g)+1))/2**m)
       if m else 1.)
    return dict(rescues=r,regressions=g,delta_pp=100*d,
                approx_half95_pp=196*max(0.,var/n)**.5,
                exact_p_two_sided=p)


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("only frozen H394 development seeds")
    policies={"H262":H262CoherentFour(),
              "H384_bayes":H384CoherentFour("bayes"),
              "H394_shadow":H394ShadowFour()}
    flags={k:bytearray(games) for k in policies}
    changes=Counter()
    first={}
    for i in range(games):
        seed=start+i
        dealt=deal(4,Random(seed))
        assert tuple(map(len,dealt))==(8,8,7,7)
        assert Counter(v for h in dealt for v in h)==Counter({
            v:3 for v in range(1,11)})
        traces={}
        for name,p in policies.items():
            won,history=play(dealt,p,Random(seed+10000000),
                             cards_per_turn=1,trace=True)
            flags[name][i]=int(won)
            traces[name]=history
            assert len(history)<=7
            if not won:
                assert len(history)==7
            assert all(tuple(s for s,_v in moves)==(0,1,2,3)
                       for _t,moves,_u in history)
            if i<audit:
                assert (independent_replay(dealt,history)>10)==won
        incumbent=traces["H262"]
        new=traces["H394_shadow"]
        assert incumbent[:min(len(incumbent),5)]==new[:min(len(new),5)]
        assert new[:6]==traces["H384_bayes"][:6]
        if flags["H262"][i]:
            assert flags["H394_shadow"][i] and incumbent==new, (
                "SHADOW SAFETY THEOREM VIOLATION",seed)
        changed=incumbent[:6]!=new[:6]
        changes["changed_early_six"]+=int(changed)
        if changed:
            assert not flags["H262"][i]
            first.setdefault("first_changed_early_prefix",seed)
        if len(new)==7:
            remaining=[list(h) for h in dealt]
            for _t,moves,_u in new[:6]:
                for seat,value in moves:
                    remaining[seat].remove(value)
            assert tuple(map(len,remaining))==(2,2,1,1)
            for seat in (0,1):
                _choice,source=shadow_choice(tuple(remaining[seat]),
                    new[6][0],new[:6],seat)
                changes[source+"_terminal_seat_events"]+=1
        if flags["H394_shadow"][i] and not flags["H262"][i]:
            first.setdefault("first_new_rescue",seed)
        if flags["H384_bayes"][i] and not flags["H394_shadow"][i]:
            first.setdefault("first_h384_win_lost_by_shadow",seed)
        if flags["H394_shadow"][i] and not flags["H384_bayes"][i]:
            first.setdefault("first_shadow_only_win",seed)
        if (i+1)%100==0:
            print("H394_PROGRESS",start,i+1,flush=True)
    pooled={
        name:dict(wins=sum(flags[name]),flags_hex=bytes(flags[name]).hex(),
                  paired_vs_H262=compare(flags[name],flags["H262"]))
        for name in ("H384_bayes","H394_shadow")
    }
    out=dict(experiment="H394",players=4,start=start,games=games,
             qualified={"wins":sum(flags["H262"]),
                        "flags_hex":bytes(flags["H262"]).hex()},
             policies=pooled,stats=dict(changes),first_witnesses=first,
             original_30_card_deal_and_seven_full_rows=True,
             all_complete_game_physical_replays=(audit==games),
             theorem_check="Original H262 winning trace literally preserved pointwise",
             caveat="H262 final prescriptions on non-H262-compatible prefixes are reference heuristics, NOT correct H394 Bayesian posterior; no championship holdout or promotion")
    print("H394_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
