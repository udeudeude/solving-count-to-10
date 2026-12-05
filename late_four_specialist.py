"""Exact FOUR STANDARD seventh-round single-seat best response.

After six full one-card rounds the two long-hand seats have two cards
each, and the other two seats have one each. Conditioning on one long
seat's own pair and public attributed history leaves only FOUR hidden
physical cards. All their allocations can be enumerated literally:
4! / 2! = 12 labeled worlds, before excluding histories impossible
under the real prearranged NeutralCutFour team policy.

This is an *exact decentralized* endgame, not an omniscient cheat.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from random import Random
from exact_belief import prior_play_compatible
from final_round_reservation import advance, independent_replay
from game import deal, play
from neutral_cut_four import NeutralCutFour
from early_shield_sound_four import strategy as sound_early
from last_copy_shield_standard import paired

def reference_four():
    return NeutralCutFour(sound_early("obsolete"))

def score_late_four(reference, own, history, me):
    if len(history)!=6 or len(own)!=2 or me not in (0,1):
        raise ValueError("seventh round FOUR, one long-hand seat and own pair")
    if any(tuple(p for p,_ in moves)!=tuple(range(4))
           for _,moves,_ in history):
        raise ValueError("only attributable complete first six rounds")
    target=history[-1][2]
    shown=Counter(v for _,moves,_ in history for _,v in moves)
    remaining=Counter({v:3-shown[v] for v in range(1,11)})
    remaining.subtract(own)
    if min(remaining.values())<0 or sum(remaining.values())!=4:
        raise ValueError("own pair incompatible with 30-card physical deck")
    if not prior_play_compatible(reference,tuple(own),history,me):
        raise AssertionError("own publicly attributed opening contradicts team policy")
    pool=tuple(v for v in range(1,11) for _ in range(remaining[v]))
    other=1-me
    totals=[0,0,0]
    for two in combinations(range(4),2):
        otherpair=tuple(sorted(pool[i] for i in two))
        if not prior_play_compatible(reference,otherpair,history,other):
            continue
        leftover=[pool[i] for i in range(4) if i not in two]
        for short2,short3 in (leftover, leftover[::-1]):
            if not prior_play_compatible(reference,(short2,),history,2):
                continue
            if not prior_play_compatible(reference,(short3,),history,3):
                continue
            try:
                othermove=reference(otherpair,target,history,other,Random(0))
            except AssertionError as exc:
                # A nested hypothetical first expert might have zero global
                # physical support even if this local pair passes replay.
                # Such an assignment contributes zero outer posterior mass.
                if "true four-player posterior impossible" in str(exc):
                    continue
                raise
            if othermove not in otherpair:
                raise AssertionError("imaginary long teammate played absent card")
            last_other=list(otherpair)
            last_other.remove(othermove)
            for j,mychoice in enumerate(own):
                seventh=[None]*4
                seventh[me]=mychoice
                seventh[other]=othermove
                seventh[2]=short2
                seventh[3]=short3
                next_target=advance(target,seventh)
                mylast=list(own)
                mylast.remove(mychoice)
                final=[mylast[0],last_other[0]]
                totals[j]+=int(next_target>10 or advance(next_target,final)>10)
            totals[2]+=1
    if not 0<totals[2]<=12:
        raise AssertionError(("true four-player posterior impossible",me,totals,history))
    return tuple(totals)

@dataclass(frozen=True)
class LateFourSpecialist:
    reference: object
    seat: int

    def __post_init__(self):
        if self.seat not in (0,1):
            raise ValueError("the two 8-card seats alone have choices in round 7")

    def __call__(self,hand,target,history,player,rng):
        old=self.reference(hand,target,history,player,rng)
        if player!=self.seat or len(history)!=6 or len(hand)!=2:
            return old
        if hand[0]==hand[1]:
            return old
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return old
        a,b,total=score_late_four(self.reference,hand,history,player)
        if hand[0]==old and b>a:
            return hand[1]
        if hand[1]==old and a>b:
            return hand[0]
        return old

def cohort(start,n,audit=50):
    if n<2: raise ValueError("at least two paired deals")
    base=reference_four()
    arms={"NeutralCutFour":base,
          "late_seat0":LateFourSpecialist(base,0),
          "late_seat1":LateFourSpecialist(base,1)}
    result={name:bytearray(n) for name in arms}
    changed=Counter()
    first={}
    for i in range(n):
        seed=start+i
        physical=deal(4,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,h=play(physical,policy,Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
            result[name][i]=won
            traces[name]=h
            if i<audit:
                assert (independent_replay(physical,h)>10)==won,(name,seed)
                assert all(tuple(p for p,_ in moves)==tuple(range(4))
                           if round_number<7 else
                           tuple(p for p,_ in moves)==(0,1)
                           for round_number,(_,moves,_) in enumerate(h))
        for name in ("late_seat0","late_seat1"):
            assert traces[name][:6]==traces["NeutralCutFour"][:6],(seed,name)
            if traces[name]!=traces["NeutralCutFour"]:
                changed[name]+=1
            if result[name][i] and not result["NeutralCutFour"][i]:
                first.setdefault((name,"rescue"),seed)
            if result["NeutralCutFour"][i] and not result[name][i]:
                first.setdefault((name,"regression"),seed)
    print("LATE_FOUR_EXACT",start,n,"wins",
          {name:sum(z) for name,z in result.items()},
          "changed",dict(changed),"first",first,flush=True)
    for name in ("late_seat0","late_seat1"):
        r,l,d,h=paired(result[name],result["NeutralCutFour"])
        print("LATE_FOUR_PAIRED",start,n,name,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return result

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=50)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
