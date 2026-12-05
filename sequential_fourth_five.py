"""FIVE STANDARD sequential precommitted specialist best responses.

The fifth nominated seat follows ConditionedFifth. The distinct fourth
nominated seat then best-responds to that *fixed changed teammate policy*,
not to an obsolete shield-only continuation. Both act simultaneously
using only private pair and attributable public history, with no chat.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random
from fourth_five import fourth_seat
from fifth_five import fifth_seat
from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import champion, paired
from policy_conditioned_posterior import ConditionedFifth, PolicyConditionedPosterior, actual_shield

@dataclass(frozen=True)
class CachedFifth:
    shield: object

    @lru_cache(maxsize=8192)
    def _choice(self, hand, target, history, player):
        return ConditionedFifth(self.shield)(
            hand, target, history, player, Random(0))

    def __call__(self, hand, target, history, player, rng):
        return self._choice(tuple(hand), target, tuple(history), player)

@dataclass(frozen=True)
class SequentialFourthFive:
    shield: object

    def __call__(self, hand, target, history, player, rng):
        fifth = CachedFifth(self.shield)
        old = fifth(hand, target, history, player, rng)
        if len(history)!=4 or len(hand)!=2 or hand[0]==hand[1]:
            return old
        if player!=fourth_seat(target):
            return old
        if player==fifth_seat(target):
            raise AssertionError("public nominations overlap")
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return old
        a,b,total=PolicyConditionedPosterior(5,fifth,hand,history,player).scores()
        if total<=0:
            raise AssertionError("true five-player physical support zero")
        if hand[0]==old and b>a:
            return hand[1]
        if hand[1]==old and a>b:
            return hand[0]
        return old

def cohort(start,n,audit=12):
    if n<2: raise ValueError("need at least two paired deals")
    shield=actual_shield(5)
    arms={"FifthFive":champion(5),"shield":shield,
          "conditioned":CachedFifth(shield),
          "sequential":SequentialFourthFive(shield)}
    result={name:bytearray(n) for name in arms}
    changed=Counter()
    first={}
    for i in range(n):
        seed=start+i
        physical=deal(5,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,h=play(physical,policy,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
            result[name][i]=won
            traces[name]=h
            if i<audit:
                assert (independent_replay(physical,h)>10)==won,(seed,name)
                assert all(tuple(p for p,_ in moves)==tuple(range(5))
                           for _,moves,_ in h)
        assert not (result["FifthFive"][i] and not result["shield"][i]),seed
        assert traces["conditioned"][:4]==traces["shield"][:4],seed
        assert traces["sequential"][:4]==traces["shield"][:4],seed
        if traces["sequential"]!=traces["conditioned"]:
            changed["fourth_action"]+=1
        if traces["conditioned"]!=traces["shield"]:
            changed["fifth_action"]+=1
        for ref in ("conditioned","shield","FifthFive"):
            if result["sequential"][i] and not result[ref][i]:
                first.setdefault((ref,"rescue"),seed)
            if result[ref][i] and not result["sequential"][i]:
                first.setdefault((ref,"regression"),seed)
    print("SEQUENTIAL_FIVE",start,n,"wins",
          {k:sum(v) for k,v in result.items()},
          "changes",dict(changed),"witnesses",first,flush=True)
    for ref in ("conditioned","shield","FifthFive"):
        r,l,d,h=paired(result["sequential"],result[ref])
        print("SEQUENTIAL_FIVE_PAIRED",start,n,"versus",ref,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return result

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=12)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
