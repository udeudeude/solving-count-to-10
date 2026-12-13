"""H626 prospective early extension of the EXISTING H223/H382 doom veto.

Changed-opening Bayesian codebooks below are PRESCRIPTIVE, not calibrated
posteriors; if an original-opening compatibility check fails, fall back to
a fixed own-hand/public-history action. No opponent residual hand is read.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass, field
from math import comb
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h382_rank_slot_certificate_standard import fatal_last_copy

CAP = {4:7, 5:6, 6:5}
BLOCKS = {4:(20630040000,20630140000),
          5:(20630050000,20630150000),
          6:(20630060000,20630160000)}
GAMES = 150
MODES = ("gap","obsolete","dual")

def fallback(hand,target,history):
    shown=Counter(v for _t,moves,_after in history for _s,v in moves)
    return min(set(hand),key=lambda v:(v>=target,shown[v],abs(v-target),v))

def choose(n,mode,hand,target,history,normal):
    """A guaranteed losing incumbent move is the ONLY first-deviation site."""
    if n not in CAP or mode not in MODES or normal not in hand:
        raise ValueError("primary one-card variant and physical own action")
    if len(history)>=CAP[n]-2 or target>10:
        return normal,None
    reason=fatal_last_copy(hand,target,history,normal,n)
    if reason is None or (mode=="gap" and reason!="unreachable_last_copy"):
        return normal,None
    options=sorted(set(hand)-{normal})
    if mode=="obsolete":
        options=[v for v in options if v<target]
    options=[v for v in options
             if fatal_last_copy(hand,target,history,v,n) is None]
    if not options:
        return normal,None
    return fallback(tuple(options),target,history),reason

@dataclass
class EarlyDoomShield:
    players: int
    mode: str
    base: object = field(init=False,repr=False)
    fallback_calls: int = field(default=0,init=False)

    def __post_init__(self):
        if self.players not in CAP or self.mode not in MODES:
            raise ValueError("FOUR/FIVE/SIX and registered mode only")
        self.base=champion_standard(self.players)

    def __call__(self,hand,target,history,seat,rng):
        try:
            planned=self.base(hand,target,history,seat,rng)
        except (AssertionError,ValueError):
            # Some modified histories cannot occur under the original
            # posterior opening. This is a LEGAL deterministic fallback,
            # not a fabricated posterior or other-players' private state.
            self.fallback_calls+=1
            planned=fallback(hand,target,history)
        return choose(self.players,self.mode,hand,target,history,planned)[0]

def paired(new,old):
    r=sum(a and not b for a,b in zip(new,old))
    l=sum(b and not a for a,b in zip(new,old))
    n=r+l
    return dict(rescues=r,regressions=l,
                delta_pp=round(100*(r-l)/len(old),5),
                exact_two_sided_p=min(1.0,2*sum(comb(n,k)
                    for k in range(min(r,l)+1))/2**n) if n else 1.0)

def first_divergence(old,new):
    for i in range(min(len(old),len(new))):
        if old[i]!=new[i]:
            return i
    assert len(old)==len(new), "different lengths, unchanged prefix"
    return None

def audit_first_deviation(original,old,new,n,mode):
    """Skeptical original-card reconstruction: EVERY changed first seat."""
    i=first_divergence(old,new)
    if i is None:
        return None
    assert i < CAP[n]-2,(n,mode,"first difference outside early scope")
    assert old[:i]==new[:i] and old[i][0]==new[i][0]
    residual=[list(h) for h in original]
    for _t,row,_a in old[:i]:
        for s,v in row:
            residual[s].remove(v)
    baseline=dict(old[i][1])
    modified=dict(new[i][1])
    reasons={}
    for s in range(n):
        if baseline[s]!=modified[s]:
            v,reason=choose(n,mode,tuple(residual[s]),old[i][0],
                            old[:i],baseline[s])
            assert v==modified[s] and reason,(
                "uncertified FIRST divergence",n,mode,s)
            reasons[s]=reason
    assert reasons
    return dict(round=i+1,target=old[i][0],reasons=reasons)

def cohort(n,start,games=GAMES):
    if n not in CAP or start not in BLOCKS[n] or not 2<=games<=GAMES:
        raise ValueError("registered independent development only")
    flags={mode:bytearray(games) for mode in ("champion",)+MODES}
    changed,reasons,fallbacks=Counter(),Counter(),Counter()
    examples={}
    for i in range(games):
        seed=start+i
        original=deal(n,Random(seed))
        assert tuple(map(len,original))==(
            (8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(v for h in original for v in h)==Counter(
            {r:3 for r in range(1,11)})
        arms={"champion":champion_standard(n)}
        arms.update({m:EarlyDoomShield(n,m) for m in MODES})
        traces={}
        for name,policy in arms.items():
            won,hist=play(original,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            assert (independent_replay(original,hist)>10)==won
            assert len(hist)<=CAP[n] and (won or len(hist)==CAP[n])
            assert all(tuple(s for s,_ in row)==tuple(range(n))
                       for _t,row,_a in hist)
            flags[name][i]=int(won)
            traces[name]=hist
            if name!="champion":
                fallbacks[name]+=policy.fallback_calls
        for mode in MODES:
            assert not(flags["champion"][i] and not flags[mode][i]),(
                "H223 theorem or policy implementation broken",n,seed,mode)
            cert=audit_first_deviation(original,traces["champion"],
                                       traces[mode],n,mode)
            if cert:
                assert not flags["champion"][i]
                changed[mode]+=1
                for reason in cert["reasons"].values():
                    reasons[mode+":"+reason]+=1
                examples.setdefault(mode+"_changed",
                                    dict(seed=seed,certificate=cert))
            if flags[mode][i] and not flags["champion"][i]:
                examples.setdefault(mode+"_rescue",
                                    dict(seed=seed,certificate=cert))
        if (i+1)%25==0:
            print("H626_PROGRESS",n,start,i+1,flush=True)
    result=dict(study="H626",players=n,start=start,games=games,
        wins={name:sum(x) for name,x in flags.items()},
        flags_hex={name:bytes(x).hex() for name,x in flags.items()},
        paired={m:paired(flags[m],flags["champion"]) for m in MODES},
        first_changed_deals=dict(changed),fatality_reasons=dict(reasons),
        changed_prefix_incompatible_fallbacks=dict(fallbacks),examples=examples,
        verified_complete_original_physical_replay=True,
        caveat="Development only; H223 old proof; altered-prefix posterior "
               "NOT recalibrated; no championship holdout.")
    print("H626_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--block",type=int,choices=(0,1),required=True)
    p.add_argument("--games",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.players,BLOCKS[a.players][a.block],a.games)
