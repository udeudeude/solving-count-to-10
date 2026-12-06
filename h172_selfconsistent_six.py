"""H172: coherent exact ORIGINAL-deal terminal posterior after H171 SIX scout.

The scout is a publicly agreed fixed private-hand lookup, learned ONLY from
H171 development deals. All live actions use own hand and public history.
Never run H126's incompatible conditional planner after changing first play.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from game import deal,play
from h171_first_round_scout import Scout
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h139_coherent_collision_standard import CoherentCollisionStandard
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from standard_champions import champion_standard

# Frozen training output from H171 exactly, with no H172 seed exposure.
SIX_LEARNED = {
    ("high",0,1):"high_singleton",
    ("low",0,0):"high_future",
    ("target",1,0):"high_future"
}
MODES=("learned","far")

@dataclass(frozen=True)
class H172Reference:
    mode:str
    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("frozen SIX opening modes only")
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<3:
            if self.mode=="learned":
                return Scout(6,SIX_LEARNED)(hand,target,history,seat,rng)
            return Scout(6,{},"far_spare")(hand,target,history,seat,rng)
        # Anonymous public fallback has no incompatible original-policy prior.
        return CoherentCollisionStandard(6,"untouched")(
            hand,target,history,seat,rng)

@dataclass(frozen=True)
class H172CorrectedSix:
    mode:str
    cap:int=10000
    passes:int=2
    def __post_init__(self):
        if self.mode not in MODES or self.cap not in (2000,10000) or self.passes not in (1,2):
            raise ValueError("H172 registered parameters")
    def __call__(self,hand,target,history,seat,rng):
        reference=H172Reference(self.mode)
        original=reference(hand,target,history,seat,rng)
        if len(history)!=3 or len(hand)!=2:
            return original
        tables,mass,stats=exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,"forward",
            "h172_"+self.mode,"initial")
        if not tables:
            return original
        pair=tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("true SIX own hand excluded",seat,pair))
        choice=tables[seat][pair]
        if choice not in hand:
            raise AssertionError("nonphysical terminal choice")
        return choice

def cohort(start,n,audit=5):
    if n<2 or not 0<=audit<=n:
        raise ValueError("at least two physical deals")
    arms={"champion":champion_standard(6)}
    for mode in MODES:
        arms[mode+"_anon"]=H172Reference(mode)
        arms[mode+"_exact"]=H172CorrectedSix(mode)
    out={name:bytearray(n) for name in arms}
    counts=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical))==(5,)*6
        traces={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            out[name][i]=int(won)
            traces[name]=trace
            if i<audit or (name!="champion" and trace!=traces["champion"]):
                assert (independent_replay(physical,trace)>10)==won
            for r,(_t,moves,_a) in enumerate(trace):
                assert tuple(p for p,_v in moves)==tuple(range(6))
        for mode in MODES:
            old=traces[mode+"_anon"]
            new=traces[mode+"_exact"]
            assert old[:3]==new[:3]
            opening=opening_only(physical,6,H172Reference(mode))
            assert opening[1]==old[:len(opening[1])]
            feasible=omniscient_two_rounds(opening[0],opening[2])
            assert not fatal_public_rank(opening[0],opening[1]) or not feasible
            counts[mode+"_feasible"]+=int(feasible)
            counts[mode+"_fatal"]+=int(fatal_public_rank(opening[0],opening[1]))
            if old[:3]!=traces["champion"][:3]:
                counts[mode+"_changed"]+=1
            if len(old)>3:
                public=tuple(old[:3])
                tables,mass,info=exact_public_team_plan_six(
                    public,10000,2,"forward","h172_"+mode,"initial")
                if tables:
                    worlds,before,after,flips=info
                    assert 0<mass and 0<=before<=after<=mass
                    counts[mode+"_planned"]+=1
                    counts[mode+"_flips"]+=flips
                    counts[mode+"_objective_increase"]+=int(after>before)
                    counts[mode+"_conditional_gain_millionths"]+=round(
                        1000000*(after-before)/mass)
                    if i<audit:
                        left=[list(h) for h in physical]
                        for _before,moves,_after in public:
                            for seat,v in moves:left[seat].remove(v)
                        reference=H172Reference(mode)
                        for seat,hand in enumerate(left):
                            pair=tuple(sorted(hand))
                            assert prior_play_compatible(reference,pair,public,seat)
                            assert pair in tables[seat]
                            assert dict(new[3][1])[seat]==tables[seat][pair]
                else:
                    counts[mode+"_skipped"]+=1
            for arm in (mode+"_anon",mode+"_exact"):
                if out[arm][i] and not out["champion"][i]:
                    witnesses.setdefault(arm+"_rescue",seed)
                if out["champion"][i] and not out[arm][i]:
                    witnesses.setdefault(arm+"_regression",seed)
        if (i+1)%100==0:
            print("H172_PROGRESS",start,i+1,
                  {k:sum(v[:i+1]) for k,v in out.items()},flush=True)
    print("H172_COMPLETE",start,n,"wins",{k:sum(v) for k,v in out.items()},
          "counts",dict(counts),"witnesses",witnesses,flush=True)
    for name in out:
        if name=="champion":continue
        r,l,d,h=paired(out[name],out["champion"])
        print("H172_PAIRED",start,n,name,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=5)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
