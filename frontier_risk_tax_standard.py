"""H97: experimental last-opening future-rank risk tax for 4/5/6 STANDARD.

A deliberately simple legal, decentralized alternative to an omniscient H96
repair oracle: each seat knows only own cards and attributed public history.
No private physical deal is consulted. These policies are exploratory,
not pointwise certified and can regress incumbent victories.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from game import deal,play
from standard_champions import champion_standard, pre_h97_four
from terminal_cut_balance_standard import CUT_ROUNDS
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


def safe_fallback(hand,target):
    obsolete=[x for x in set(hand) if x<target]
    if obsolete:
        return min(obsolete)
    return min(set(hand),key=lambda v:(abs(v-target),v))


@dataclass(frozen=True)
class FrontierRiskTax:
    players:int
    base:object
    gap:int=0
    preference:str="obsolete"

    def __post_init__(self):
        if self.players not in (4,5,6) or self.gap not in (0,1,2,4):
            raise ValueError("invalid primary STANDARD variant or risk gap")
        if self.preference not in ("obsolete","frontier"):
            raise ValueError("invalid predeal risk preference")

    def __call__(self,hand,target,history,player,rng):
        try:
            normal=self.base(hand,target,history,player,rng)
        except (AssertionError,ValueError):
            # Changed earlier choices can make an incumbent's old Bayesian
            # likelihood impossible. Never fabricate a posterior in response.
            if len(history)<=CUT_ROUNDS[self.players]-1:
                raise
            normal=safe_fallback(hand,target)
        if normal not in hand:
            raise AssertionError("reference/fallback selected absent card")
        if len(history)!=CUT_ROUNDS[self.players]-1:
            return normal
        shown=Counter(v for _t,moves,_a in history for _p,v in moves)
        if (target>10 or shown[normal]!=2 or normal<=target+self.gap
            or any(shown[v]==3 for v in range(target,11))):
            return normal
        safe=[v for v in sorted(set(hand)) if v!=normal and
              (v<target or shown[v]<2)]
        if not safe:
            return normal
        if self.preference=="obsolete":
            return min(safe,key=lambda v:(v>=target,abs(v-target),v))
        return min(safe,key=lambda v:(v<target,abs(v-target),v))


def cohort(players,start,n,audit=12):
    if players not in (4,5,6) or n<2:
        raise ValueError("primary STANDARD 4/5/6 only")
    base=pre_h97_four() if players==4 else champion_standard(players)
    candidates={
        "gap0_obsolete":FrontierRiskTax(players,base,0,"obsolete"),
        "gap1_obsolete":FrontierRiskTax(players,base,1,"obsolete"),
        "gap2_obsolete":FrontierRiskTax(players,base,2,"obsolete"),
        "gap0_frontier":FrontierRiskTax(players,base,0,"frontier"),
    }
    policies={"champion":base,**candidates}
    results={key:bytearray(n) for key in policies}
    modifications=Counter()
    first={}
    cut=CUT_ROUNDS[players]
    for i in range(n):
        seed=start+i
        initial=deal(players,Random(seed))
        traces={}
        for name,policy in policies.items():
            won,trace=play(initial,policy,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            results[name][i]=won
            traces[name]=trace
            if i<audit:
                assert (independent_replay(initial,trace)>10)==won
                for r,(_t,moves,_a) in enumerate(trace):
                    assert tuple(p for p,_ in moves)==tuple(
                        p for p,h in enumerate(initial) if len(h)>r)
        for name in candidates:
            old=traces["champion"]
            now=traces[name]
            assert old[:cut-1]==now[:cut-1]
            if old!=now:
                modifications[name]+=1
                first.setdefault((name,"changed"),seed)
            if results[name][i] and not results["champion"][i]:
                first.setdefault((name,"rescue"),seed)
            if results["champion"][i] and not results[name][i]:
                first.setdefault((name,"regression"),seed)
    print("H97_FRONTIER_TAX",players,start,n,
          "wins",{name:sum(out) for name,out in results.items()},
          "changed_deals",dict(modifications),
          "witnesses",{str(k):v for k,v in first.items()},flush=True)
    for name in candidates:
        r,l,d,h=paired(results[name],results["champion"])
        print("H97_PAIRED",players,start,n,name,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,5),"half95_pp",round(h,5),flush=True)
    return results


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("n",type=int)
    parser.add_argument("--audit",type=int,default=12)
    a=parser.parse_args()
    cohort(a.players,a.start,a.n,a.audit)
