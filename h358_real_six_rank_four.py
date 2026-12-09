"""H358: full original SIX five-round Bayesian rank-four firebreak trial.

Prospectively frozen in H358_FROZEN_REAL_SIX_FOURTH_RANK_CHART.md before
seeing any H358 full-game results. Six paired policies on the same original
physical thirty-card deal. Every live action sees ONLY own private hand,
public attributed history and a deterministic predeal codebook.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from h355_rank_four_firebreak import first_card
from h348_single_nominee_safe_chart_six import H348CoherentSix
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six

MODES=("baseline_min4","idle_min5","idle_cycle5")
STARTS=(15236000000,15237000000)
GAMES=300
CAP=10000


@dataclass(frozen=True)
class H358Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("unregistered H358 original first-card mode")

    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<6:
            raise ValueError("legal SIX active private seat required")
        if not history:
            if target!=1:
                raise AssertionError("original first-round target is one")
            return first_card(hand,seat,6,self.mode)
        if len(history)<3:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)


@lru_cache(maxsize=192)
def h358_plan(public,mode):
    if len(public)!=3 or mode not in MODES:
        raise ValueError("H358 requires three original public complete rounds")
    return exact_public_team_plan_six(tuple(public),CAP,2,"best",
                "h358_"+mode,"initial","portfolio")


@dataclass(frozen=True)
class H358CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("only precommitted H358 modes allowed")

    def __call__(self,hand,target,history,seat,rng):
        opening=H358Opening(self.mode)
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,info=h358_plan(tuple(history),self.mode)
        if not tables:
            return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H358 original posterior excludes actual own pair",
                                  self.mode,seat,own))
        if not 0<=info[1]<=info[2]<=mass:
            raise AssertionError("original posterior policy expected value regressed")
        chosen=tables[seat][own]
        if chosen not in hand:
            raise AssertionError("hypothetical original hand chose absent card")
        return chosen


def exact_p(a,b):
    n=a+b
    if n==0:
        return 1.0
    return min(1.0,2*sum(comb(n,k) for k in range(min(a,b)+1))/2**n)


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("only frozen H358 new ORIGINAL development blocks")
    policies={
        "H196":champion_standard(6),
        "H348_promote2":H348CoherentSix("promote2"),
        "H358_baseline_min4":H358CoherentSix("baseline_min4"),
        "H358_idle_min5":H358CoherentSix("idle_min5"),
        "H358_idle_cycle5":H358CoherentSix("idle_cycle5"),
        "H358_same_early_weak":H358Opening("idle_cycle5"),
    }
    stats=Counter()
    first={}
    comparisons=("H196","H348_promote2","H358_baseline_min4",
                 "H358_idle_min5","H358_same_early_weak")
    for index in range(games):
        seed=start+index
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical))==(5,)*6
        assert Counter(v for h in physical for v in h)==Counter(
            {v:3 for v in range(1,11)})
        outcomes={}
        transcripts={}
        for name,policy in policies.items():
            won,transcript=play(physical,policy,Random(seed+10000000),
                                cards_per_turn=1,trace=True)
            assert len(transcript)<=5
            assert all(tuple(seat for seat,_ in actions)==tuple(range(6))
                       for _,actions,_ in transcript)
            if index<audit:
                assert (independent_replay(physical,transcript)>10)==won
            if not won:
                assert len(transcript)==5
            outcomes[name]=won
            transcripts[name]=transcript
            stats[name+"_wins"]+=int(won)
            row=Counter(rank for _,rank in transcript[0][1])
            stats[name+"_first_rank1_unique"]+=int(row[1]==1)
            stats[name+"_first_chain_through3"]+=int(transcript[0][2]>=4)
            stats[name+"_first_chain_through4"]+=int(transcript[0][2]>=5)
            stats[name+"_first_rank4_triple"]+=int(row[4]==3)
            stats[name+"_first_other_high_triple"]+=int(any(
                row[v]==3 for v in range(5,11)))
            if row[4]==3:
                first.setdefault(name+"_first_rank4_doom",seed)
            used=Counter()
            for round_idx,(_before,actions,after) in enumerate(transcript):
                used.update(rank for _,rank in actions)
                if round_idx==2 and after<=10:
                    stats[name+"_after_three_rank_viable"]+=int(
                        all(used[rank]<3 for rank in range(after,11)))
                    stats[name+"_after_three_rank_dead"]+=int(
                        any(used[rank]==3 for rank in range(after,11)))
        assert transcripts["H358_idle_cycle5"][:3]==transcripts[
            "H358_same_early_weak"][:3]
        for mode in MODES:
            label="H358_"+mode
            if mode in ("idle_min5","idle_cycle5"):
                assert Counter(rank for _,rank in transcripts[label][0][1])[4]<=2
        for base in comparisons:
            key="H358_idle_cycle5_vs_"+base+"_"
            if outcomes["H358_idle_cycle5"] and not outcomes[base]:
                stats[key+"rescues"]+=1
                first.setdefault(key+"rescue",seed)
            if outcomes[base] and not outcomes["H358_idle_cycle5"]:
                stats[key+"regressions"]+=1
                first.setdefault(key+"regression",seed)
        for mode in ("idle_min5","baseline_min4"):
            label="H358_"+mode
            key=label+"_vs_H196_"
            if outcomes[label] and not outcomes["H196"]:
                stats[key+"rescues"]+=1
                first.setdefault(key+"rescue",seed)
            if outcomes["H196"] and not outcomes[label]:
                stats[key+"regressions"]+=1
                first.setdefault(key+"regression",seed)
        for mode in MODES:
            label="H358_"+mode
            trace=transcripts[label]
            if len(trace)<=3:
                continue
            public=tuple(trace[:3])
            tables,mass,info=h358_plan(public,mode)
            stats[label+"_posterior_eligible"]+=int(bool(tables))
            stats[label+"_posterior_capped"]+=int(not tables and info[0]>CAP)
            if tables:
                stats[label+"_posterior_strict_gain"]+=int(info[2]>info[1])
                if index<audit:
                    real_residual=[list(h) for h in physical]
                    for _before,actions,_after in public:
                        for seat,rank in actions:
                            real_residual[seat].remove(rank)
                    for seat,h in enumerate(real_residual):
                        own=tuple(sorted(h))
                        assert len(own)==2
                        assert prior_play_compatible(H358Opening(mode),own,
                                                     public,seat)
                        assert own in tables[seat]
                        assert dict(trace[3][1])[seat]==tables[seat][own]
        stats["games"]+=1
        if (index+1)%50==0:
            print("H358_PROGRESS",start,index+1,
                  {k:stats[k+"_wins"] for k in policies},flush=True)
    paired={}
    for base in comparisons:
        prefix="H358_idle_cycle5_vs_"+base+"_"
        a,b=stats[prefix+"rescues"],stats[prefix+"regressions"]
        paired["idle_cycle5_vs_"+base]=dict(
            rescues=a,regressions=b,exact_two_sided_p=exact_p(a,b))
    for mode in ("idle_min5","baseline_min4"):
        prefix="H358_"+mode+"_vs_H196_"
        a,b=stats[prefix+"rescues"],stats[prefix+"regressions"]
        paired[mode+"_vs_H196"]=dict(
            rescues=a,regressions=b,exact_two_sided_p=exact_p(a,b))
    result=dict(players=6,seed_start=start,games=games,
                original_rules="physical 30-card six-seat FIVE simultaneous rounds",
                physically_replayed_all=(audit==games),
                independent_deal_prior_per_changed_mode=True,
                no_hidden_hand_leak=True,untouched_holdouts_consumed=False,
                stats=dict(sorted(stats.items())),paired=paired,witnesses=first)
    print("H358_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=STARTS)
    parser.add_argument("games",nargs="?",type=int,default=GAMES)
    parser.add_argument("--audit",type=int,default=GAMES)
    args=parser.parse_args()
    cohort(args.start,args.games,args.audit)
