"""H176: preregistered selective SIX first-turn rule with CORRECT public posterior.

H174 exploratory actual-game data suggested a potentially positive local
subgroup: the first seat's H116 reference action is high (>3), the seat
has no 1, and it owns a duplicated future rank. In just this subgroup,
select the highest singleton rank. All other turns use frozen H116.
EVERY player reconstructs the common true original-physical posterior
under this WHOLE new precommitted conditional policy. An obsolete
H126/H172 posterior is NEVER substituted.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from h171_first_round_scout import feature, action
from standard_champions import champion_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

SELECTED_FEATURE=("high",0,1)

@dataclass(frozen=True)
class H176Opening:
    def __call__(self,hand,target,history,seat,rng):
        base=pre_h126_six()(hand,target,history,seat,rng)
        if not history and seat==0 and feature(hand,base)==SELECTED_FEATURE:
            choice=action(hand,base,"high_singleton")
            if choice not in hand:
                raise AssertionError("H176 illegal private selection")
            return choice
        return base

@dataclass(frozen=True)
class H176CorrectedSix:
    cap:int=10000
    passes:int=2

    def __post_init__(self):
        if self.cap not in (2000,10000) or self.passes not in (1,2):
            raise ValueError("H176 fixed publicly agreed optimizer budgets")

    def __call__(self,hand,target,history,seat,rng):
        original=H176Opening()(hand,target,history,seat,rng)
        if len(history)!=3 or len(hand)!=2:
            return original
        tables,mass,stats=exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,"forward",
            "h176_high_singleton","initial")
        if not tables:
            # NEVER fall back to an incompatible original-policy H126 posterior.
            return original
        pair=tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("actual own SIX pair excluded",seat,pair))
        move=tables[seat][pair]
        if move not in hand:
            raise AssertionError("H176 terminal move absent from own hand")
        return move

def cohort(start,n,audit=5):
    if n<2 or not 0<=audit<=n:
        raise ValueError("at least two deals and legal audit count")
    arms={"champion":champion_standard(6),
          "selected_plain":H176Opening(),
          "selected_exact":H176CorrectedSix()}
    wins={k:bytearray(n) for k in arms}
    feasible={k:bytearray(n) for k in arms}
    stats=Counter(); witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        base=pre_h126_six()(tuple(hands[0]),1,(),0,Random(0))
        own_code=feature(tuple(hands[0]),base)
        changed=H176Opening()(tuple(hands[0]),1,(),0,Random(0))!=base
        if changed:
            assert own_code==SELECTED_FEATURE
            stats["changed_deals"]+=1
        if own_code==SELECTED_FEATURE:
            stats["eligible_deals"]+=1
        traces={}
        for name,policy in arms.items():
            won,trace=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            wins[name][i]=int(won);traces[name]=trace
            opener=champion_standard(6) if name=="champion" else H176Opening()
            opening=opening_only(hands,6,opener)
            assert trace[:len(opening[1])]==opening[1]
            good=omniscient_two_rounds(opening[0],opening[2])
            feasible[name][i]=int(good)
            assert not fatal_public_rank(opening[0],opening[1]) or not good
            assert not won or good
            if i<audit:
                assert (independent_replay(hands,trace)>10)==won
                assert all(tuple(p for p,_v in moves)==tuple(range(6))
                           for _before,moves,_after in trace)
            if name!="champion":
                if won and not wins["champion"][i]:
                    witnesses.setdefault(name+"_rescue",seed)
                if wins["champion"][i] and not won:
                    witnesses.setdefault(name+"_regression",seed)
        assert traces["selected_plain"][:3]==traces["selected_exact"][:3]
        assert feasible["selected_plain"][i]==feasible["selected_exact"][i]
        if not changed:
            assert traces["champion"][:3]==traces["selected_exact"][:3]
        if len(traces["selected_exact"])>3:
            prefix=tuple(traces["selected_exact"][:3])
            tables,mass,meta=exact_public_team_plan_six(
                prefix,10000,2,"forward","h176_high_singleton","initial")
            if tables:
                stats["planned"]+=1
                assert mass>0 and meta[2]>=meta[1]
                stats["positive_objective"]+=int(meta[2]>meta[1])
                if i<audit:
                    residual=[list(h) for h in hands]
                    for _before,moves,_after in prefix:
                        for seat,rank in moves:residual[seat].remove(rank)
                    for seat,hand in enumerate(residual):
                        pair=tuple(sorted(hand))
                        assert prior_play_compatible(H176Opening(),pair,prefix,seat)
                        assert pair in tables[seat]
                        assert dict(traces["selected_exact"][3][1])[seat]==tables[seat][pair]
            else:
                stats["skipped"]+=1
        if (i+1)%100==0:
            print("H176_PROGRESS",start,i+1,flush=True)
    totals={name:sum(x) for name,x in wins.items()}
    ceilings={name:sum(x) for name,x in feasible.items()}
    print("H176_COMPLETE",start,n,"wins",totals,"physical",ceilings,
          "stats",dict(stats),"witnesses",witnesses,flush=True)
    for name in ("selected_plain","selected_exact"):
        r,l,d,h=paired(wins[name],wins["champion"])
        print("H176_PAIRED",start,n,name,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return wins,feasible

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=5)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)
