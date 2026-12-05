"""H100 REAL public-hash contention candidate, 4/5/6 STANDARD DEVELOPMENT.

Only the acting player's own hand and publicly attributable past plays enter
its decision. No H98 full-information oracle labels are used. Every active
seat still plays one actual card, including unpermitted seats.
NOT an established champion, and NOT mathematically no-regression.
"""
from collections import Counter
from dataclasses import dataclass,field
from hashlib import sha256
from random import Random
import argparse
from game import deal,play
from standard_champions import champion_standard
from terminal_cut_balance_standard import CUT_ROUNDS
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

def public_permission(players,history,player,numerator,denominator,
                      salt="H100-20261205"):
    if (players not in (4,5,6) or not 0<=player<players
        or not isinstance(numerator,int) or not isinstance(denominator,int)
        or denominator<=0 or not 0<=numerator<=denominator):
        raise ValueError("invalid public permission parameters")
    if numerator==0:return False
    if numerator==denominator:return True
    # Never use process-dependent hash() or private hands as the hash input.
    payload=repr((salt,players,tuple(history),player)).encode("utf-8")
    u=int.from_bytes(sha256(payload).digest()[:8],"big")
    return u*denominator<numerator*(1<<64)

def harmless_alternative(hand,target,shown):
    options=sorted({v for v in hand if v!=target and
                    (v<target or shown[v]<2)})
    return min(options,key=lambda v:(v>=target,v)) if options else None

def fallback_after_changed_prefix(hand,target,history):
    """Legal but deliberately NON-BAYESIAN fallback for incompatible histories.

    Count fallbacks; any resulting weakness must not be blamed on the old
    champion or presented as calibrated posterior inference.
    """
    shown=Counter(v for _,moves,_ in history for _,v in moves)
    return min(set(hand),key=lambda v:(v>=target,
        v>=target and shown[v]==2,abs(v-target),v))

@dataclass(frozen=True)
class PublicContention:
    players:int
    base:object
    numerator:int=1
    denominator:int=2
    mode:str="assist"   # assist; defer; both
    salt:str="H100-20261205"
    telemetry:Counter=field(default_factory=Counter,compare=False,repr=False)

    def __post_init__(self):
        if (self.players not in (4,5,6) or self.mode not in
            ("assist","defer","both") or not isinstance(self.numerator,int)
            or not isinstance(self.denominator,int) or
            self.denominator<=0 or not 0<=self.numerator<=self.denominator):
            raise ValueError("invalid frozen predeal protocol")

    def __call__(self,hand,target,history,player,rng):
        cut=CUT_ROUNDS[self.players]
        try:
            normal=self.base(hand,target,history,player,rng)
        except (AssertionError,ValueError):
            if len(history)<cut:raise
            self.telemetry["incompatible_posterior_fallback"]+=1
            normal=fallback_after_changed_prefix(hand,target,history)
        if not isinstance(normal,int) or normal not in hand:
            raise AssertionError("reference/fallback chose absent own card")
        if len(history)!=cut-1 or target>10 or target not in hand:
            return normal
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return normal
        allowed=public_permission(self.players,history,player,
                    self.numerator,self.denominator,self.salt)
        if self.mode in ("assist","both") and allowed and normal!=target:
            if normal<target or shown[normal]<2:
                self.telemetry["assist"]+=1
                return target
        if (self.mode in ("defer","both") and not allowed and normal==target
            and shown[target]<2):
            alt=harmless_alternative(hand,target,shown)
            if alt is not None:
                self.telemetry["defer"]+=1
                return alt
        return normal

def cohort(players,start,n,audit=8):
    if players not in (4,5,6) or n<2:
        raise ValueError("primary 4/5/6 one-card STANDARD")
    base=champion_standard(players)
    arms={"champion":base}
    for mode in ("assist","defer","both"):
        for label,num,den in (("half",1,2),("nominal",1,players)):
            arms[mode+"_"+label]=PublicContention(players,base,num,den,mode)
    wins={name:bytearray(n) for name in arms}
    changed=Counter();first={}
    cut=CUT_ROUNDS[players]
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,hist=play(hands,policy,Random(seed+10_000_000),
                          trace=True,cards_per_turn=1)
            wins[name][i]=won
            traces[name]=hist
            if i<audit:
                assert (independent_replay(hands,hist)>10)==won,(name,seed)
                for r,(_t,moves,_a) in enumerate(hist):
                    assert tuple(p for p,_v in moves)==tuple(
                        p for p,h in enumerate(hands) if len(h)>r),(name,seed)
        for name in arms:
            if name=="champion":continue
            assert traces[name][:cut-1]==traces["champion"][:cut-1],(name,seed)
            if traces[name]!=traces["champion"]:
                changed[name]+=1
                first.setdefault((name,"changed"),seed)
            if wins[name][i] and not wins["champion"][i]:
                first.setdefault((name,"rescue"),seed)
            if wins["champion"][i] and not wins[name][i]:
                first.setdefault((name,"regression"),seed)
    print("H100_PUBLIC_CONTENTION",players,start,n,
          "wins",{name:sum(v) for name,v in wins.items()},
          "changed",dict(changed),
          "witnesses",{str(k):v for k,v in first.items()},
          "telemetry",{k:dict(v.telemetry) for k,v in arms.items()
                       if isinstance(v,PublicContention)},flush=True)
    for name in arms:
        if name=="champion":continue
        r,l,d,h=paired(wins[name],wins["champion"])
        print("H100_PAIRED",players,start,n,name,"rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    return wins

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("n",type=int)
    p.add_argument("--audit",type=int,default=8)
    a=p.parse_args()
    cohort(a.players,a.start,a.n,a.audit)
