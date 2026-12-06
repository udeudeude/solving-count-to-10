"""H148: decentralized, rotating target-rank sponsor fanout for STANDARD.

Development-only: no hidden-hand communication, no original-policy posterior
reused after altered openings. Every action takes only an own hand, public
attributable history, current target, seat, and prearranged deterministic rule.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal,play
from h134_prefix_ceiling_standard import CUT
from h139_coherent_collision_standard import CoherentCollisionStandard
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

MODES=("pair_relay","triple_relay","pair_guarded")


def sponsors(target,round_number,players,fanout):
    if players not in CUT or not 1<=target<=10 or not 1<=fanout<=players:
        raise ValueError("invalid public sponsor parameters")
    anchor=(target-1+round_number)%players
    return tuple((anchor+i)%players for i in range(fanout))


def detour(hand,target,history,seat,normal,players,mode):
    if players not in CUT or mode not in MODES or not 0<=seat<players:
        raise ValueError("invalid variant, mode or seat")
    values=sorted(set(hand))
    if not values or normal not in values:
        raise ValueError("normal must be held")
    if len(history)>=CUT[players] or normal!=target or len(values)<2:
        return normal
    shown=Counter(v for _t,moves,_a in history for _p,v in moves)
    remaining_target=3-shown[target]
    if remaining_target<=0:
        raise ValueError("active target already physically exhausted")
    if remaining_target==1:
        return normal
    fanout=3 if mode=="triple_relay" else 2
    if seat in sponsors(target,len(history),players,fanout):
        return normal
    candidates=[v for v in values if v!=normal]
    if mode=="pair_guarded":
        candidates=[v for v in candidates if v<target or shown[v]<2]
    if not candidates:
        return normal
    return min(candidates,key=lambda v:(
        v>=target,
        shown[v]==2 if v>=target else False,
        abs(v-target-1),shown[v],v))


@dataclass(frozen=True)
class TargetFanout:
    players:int
    mode:str
    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("only 4/5/6 one-card STANDARD registered modes")
    def __call__(self,hand,target,history,seat,rng):
        # The unchanged standard opening is only queried before its cut.
        # At the cut it uses its own anonymous terminal, never an
        # incompatible policy-conditioned posterior.
        base=CoherentCollisionStandard(self.players,
            "last" if self.players==5 else "untouched")(
            hand,target,history,seat,rng)
        return detour(hand,target,history,seat,base,self.players,self.mode)


def first_public_death(trace):
    spent=Counter()
    for r,(_t,moves,after) in enumerate(trace,1):
        spent.update(v for _p,v in moves)
        if after<=10 and any(spent[v]==3 for v in range(after,11)):
            return r
    return None


def cohort(players,start,n,audit=8):
    if players not in CUT or n<2 or not 0<=audit<=n:
        raise ValueError("4/5/6 and at least two deals required")
    arms={"champion":champion_standard(players),
          "anonymous":CoherentCollisionStandard(players,
            "last" if players==5 else "untouched")}
    arms.update({mode:TargetFanout(players,mode) for mode in MODES})
    won={k:bytearray(n) for k in arms}
    stats=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        physical=deal(players,Random(seed))
        traces={}
        for name,policy in arms.items():
            outcome,trace=play(physical,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
            won[name][i]=outcome
            traces[name]=trace
            if i<audit or (name!="champion" and trace!=traces["champion"]):
                assert (independent_replay(physical,trace)>10)==outcome,(
                    players,seed,name,"source replay")
            assert tuple(map(len,physical))==(
                (8,8,7,7) if players==4 else (30//players,)*players)
            for round_index,(_t,moves,_a) in enumerate(trace):
                assert tuple(p for p,_v in moves)==tuple(
                    p for p,h in enumerate(physical) if len(h)>round_index)
            death=first_public_death(trace)
            stats[name+"_public_fatal_deals"]+=int(death is not None)
            if death is not None:
                stats[name+"_firstdeath_r"+str(death)]+=1
        assert traces["champion"][:CUT[players]]==traces["anonymous"][:CUT[players]]
        for mode in MODES:
            if traces[mode][:CUT[players]]!=traces["champion"][:CUT[players]]:
                stats[mode+"_changed_opening"]+=1
                witnesses.setdefault(mode+"_changed",seed)
            if won[mode][i] and not won["champion"][i]:
                witnesses.setdefault(mode+"_rescue",seed)
            if won["champion"][i] and not won[mode][i]:
                witnesses.setdefault(mode+"_regression",seed)
        if (i+1)%250==0:
            print("H148_PROGRESS",players,start,i+1,
                  {k:sum(v[:i+1]) for k,v in won.items()},flush=True)
    print("H148_RESULT",players,start,n,"wins",
          {k:sum(v) for k,v in won.items()},"stats",dict(stats),
          "witnesses",witnesses,flush=True)
    for mode in MODES:
        for baseline in ("champion","anonymous"):
            r,l,d,h=paired(won[mode],won[baseline])
            print("H148_PAIRED",players,start,n,mode,baseline,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return won


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=8)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
