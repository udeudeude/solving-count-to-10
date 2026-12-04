"""Session 42b: public vacancy authorization versus private spontaneous rescue.

A *publicly certified* target-owner failure can license a single preassigned
backup seat to play the target. Distinct from unilateral two-copy overrides:
one publicly named seat is allowed to act even with one target card.
No after-deal discussion or hidden-hand observations.

Training seed blocks: 116500000..116502399 (five), and
116600000..116602399 (six); holdouts NOT dispatched.
"""
from dataclasses import dataclass
from random import Random
from public_inference import PublicInference
from five_exact import five_champion
from evolved_codebook import BOOK,BookSix
from game import deal,play
from final_round_reservation import independent_replay
from search_multiplayer_protocols import paired

def history_absences(base,history,n):
    """Public logical absence statements, NOT revealed private hands."""
    known=[set() for _ in range(n)]
    for r,(before,moves,after) in enumerate(history):
        if n==5:
            earlier=history[:r]
            absence,move_counts=base.observed_absences(earlier)
            owner=base.owner(before,r,absence,move_counts)
        else:
            owner=BOOK[r][before-1]
        if owner is None:continue
        own=[v for p,v in moves if p==owner]
        if len(own)!=1:
            raise AssertionError("owner not publicly active")
        # Five's owner gives target priority above EVERY other card.
        # Six's owner may prioritize a certified future card instead,
        # so only an OBSOLETE play proves the target absent.
        if own[0]!=before and (n==5 or own[0]<before):
            known[owner].add(before)
    return known

@dataclass(frozen=True)
class AuthorizedRescue:
    n:int
    trigger:str
    copies:int=1

    def __post_init__(self):
        if self.n not in (5,6) or self.trigger not in (
                "current_absent","any_absent","stalled"):
            raise ValueError("invalid public-vacancy rule")
        if self.copies not in (1,2):
            raise ValueError("invalid private multiplicity threshold")

    def __call__(self,hand,target,history,player,rng):
        base=five_champion() if self.n==5 else BookSix()
        old=base(hand,target,history,player,rng)
        if not history or hand.count(target)<self.copies:
            return old
        public=history_absences(base,history,self.n)
        if self.n==5:
            absent,moves=base.observed_absences(history)
            current_owner=base.owner(target,len(history),absent,moves)
        else:
            current_owner=BOOK[len(history)][target-1]
        if current_owner is None:return old
        if self.trigger=="current_absent":
            enabled=target in public[current_owner]
        elif self.trigger=="any_absent":
            enabled=any(target in h for h in public)
        else:
            enabled=(history[-1][0]==target==history[-1][2])
        if not enabled:
            return old
        # Nomination is fully public, by seat order; bypass certified absentees.
        backup=next((p for shift in range(1,self.n)
                     if (p:=(current_owner+shift)%self.n)!=current_owner
                     and target not in public[p]),None)
        return target if player==backup else old

def candidates(n):
    base=five_champion() if n==5 else BookSix()
    return {"base":base,
            **{f"{trigger}_c{copies}":AuthorizedRescue(n,trigger,copies)
               for trigger in ("current_absent","any_absent","stalled")
               for copies in (1,2)}}

def cohort(n,start,count=2400):
    policies=candidates(n)
    out={k:bytearray(count) for k in policies}
    examples={}
    for i in range(count):
        seed=start+i
        hands=deal(n,Random(seed))
        for name,policy in policies.items():
            if i<20:
                w,h=play(hands,policy,trace=True,cards_per_turn=1)
                assert (independent_replay(hands,h)>10)==w
                assert all(len(moves)==n for _,moves,_ in h)
            else:
                w=play(hands,policy,cards_per_turn=1)
            out[name][i]=int(w)
        for key in policies:
            if key!="base" and out[key][i]!=out["base"][i]:
                examples.setdefault((key,bool(out[key][i])),seed)
    print("VACANCY",n,start,count,"baseline",sum(out["base"]),flush=True)
    for name in policies:
        if name=="base":continue
        a,b=out[name],out["base"]
        resc,reg,g,h=paired(a,b)
        print("  ",name,"wins",sum(a),"rescues",resc,"regress",reg,
              "gain_pp",round(100*g,4),"95_half_pp",round(100*h,4),
              "rescue_seed",examples.get((name,True)),
              "regression_seed",examples.get((name,False)),flush=True)
    return out

if __name__=="__main__":
    for n in (5,6):
        cohort(n,116000000+100000*n)
