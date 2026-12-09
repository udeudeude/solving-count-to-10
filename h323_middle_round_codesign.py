"""H323 SIX: co-design rounds two/three after rank-protected first turn."""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random
import argparse
import json
from game import deal, play
from h317_six_rank_firewall import H317Opening, H317CoherentSix
from h186_count_certificate_standard import CountCertificateCharter
from standard_champions import champion_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h322_temporal_failure_atlas import examine, death_by

MODES=("certificate","mutex")
STARTS=(3521060000,3522060000)
GAMES=300
CAP=10000

@dataclass(frozen=True)
class H323Opening:
    mode: str
    def __post_init__(self):
        if self.mode not in MODES: raise ValueError("nonpreagreed mode")
    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<6:
            raise ValueError("active SIX seat and own hand only")
        if not history:
            return H317Opening("duplicate_cyclic")(hand,target,history,seat,rng)
        if len(history)>=3:
            return pre_h126_six()(hand,target,history,seat,rng)
        intended=CountCertificateCharter(6,"count_rotate_certificate")(
            hand,target,history,seat,rng)
        if self.mode=="certificate" or not 2<=target<=10:
            return intended
        spent=Counter(v for _before,moves,_after in history for _s,v in moves)
        if spent[target]!=1: return intended
        owner=(target-1+len(history))%6
        if seat==owner and target in hand: return target
        if seat!=owner and intended==target:
            alternatives=[v for v in hand if v!=target]
            if alternatives:
                copies=Counter(hand)
                return min(alternatives,key=lambda v:(v>=target,-copies[v],v))
        return intended

@lru_cache(maxsize=200)
def h323_plan(public,mode):
    if mode not in MODES or len(public)!=3: raise ValueError("bad policy-conditioned third-round cutoff")
    return exact_public_team_plan_six(tuple(public),CAP,2,"best",
                                     "h323_"+mode,"initial","portfolio")

@dataclass(frozen=True)
class H323CoherentSix:
    mode: str
    def __post_init__(self):
        if self.mode not in MODES: raise ValueError("bad coherent mode")
    def __call__(self,hand,target,history,seat,rng):
        opening=H323Opening(self.mode)
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,stats=h323_plan(tuple(history),self.mode)
        if not tables: return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]: raise AssertionError(("actual own pair excluded",seat,own))
        if not 0<=stats[1]<=stats[2]<=mass: raise AssertionError("posterior objective regressed")
        value=tables[seat][own]
        if value not in hand: raise AssertionError("nonphysical selection")
        return value

def paired_p(a,b):
    n=a+b
    return min(1.,2*sum(comb(n,j) for j in range(min(a,b)+1))/2**n) if n else 1.

def cohort(mode,start,games=GAMES,audit=GAMES):
    if mode not in MODES or start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("not preregistered H323 cohort")
    if not 0<=audit<=games: raise ValueError("invalid audit count")
    policies={"H196":champion_standard(6),
              "H317":H317CoherentSix("duplicate_cyclic"),
              "weak":H323Opening(mode),
              "H323":H323CoherentSix(mode)}
    totals=Counter()
    witnesses={}
    for i in range(games):
        seed=start+i
        cards=deal(6,Random(seed))
        assert tuple(map(len,cards))==(5,)*6
        assert Counter(v for h in cards for v in h)==Counter({v:3 for v in range(1,11)})
        traces,infos={},{}
        for name,policy in policies.items():
            won,trace=play(cards,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            traces[name]=trace
            totals[name+"_wins"]+=int(won)
            if i<audit:
                assert (independent_replay(cards,trace)>10)==won
                assert all(tuple(s for s,_v in moves)==tuple(range(6))
                           for _before,moves,_after in trace)
            info=examine(cards,trace,won)
            infos[name]=info
            for rd in (1,2,3):
                totals[name+"_alive_after_"+str(rd)]+=int(not death_by(info,rd))
            totals[name+"_round_one_depth"]+=trace[0][2]
            totals[name+"_round_three_depth"]+=trace[min(2,len(trace)-1)][2]
        assert traces["H323"][:3]==traces["weak"][:3]
        assert traces["H323"][0]==traces["H317"][0]
        totals["changed_rounds_two_three_from_H317"]+=int(
            traces["H323"][1:3]!=traces["H317"][1:3])
        for base in ("H196","H317","weak"):
            new=infos["H323"]["win"]
            old=infos[base]["win"]
            if new and not old:
                totals["rescue_vs_"+base]+=1
                witnesses.setdefault("rescue_vs_"+base,seed)
            if old and not new:
                totals["regression_vs_"+base]+=1
                witnesses.setdefault("regression_vs_"+base,seed)
        if len(traces["H323"])>3:
            public=tuple(traces["H323"][:3])
            tables,mass,stats=h323_plan(public,mode)
            totals["eligible_public_plan"]+=int(bool(tables))
            totals["capped_public_plan"]+=int(not tables and stats[0]>CAP)
            if tables:
                assert 0<=stats[1]<=stats[2]<=mass
                totals["strict_posterior_gain"]+=int(stats[2]>stats[1])
                if i<audit:
                    remaining=[list(h) for h in cards]
                    for _before,moves,_after in public:
                        for seat,v in moves: remaining[seat].remove(v)
                    for seat,hand in enumerate(remaining):
                        own=tuple(sorted(hand))
                        assert prior_play_compatible(H323Opening(mode),own,public,seat)
                        assert own in tables[seat]
                        assert tables[seat][own] in own
        if (i+1)%50==0:print("H323_PROGRESS",mode,start,i+1,flush=True)
    result={"players":6,"mode":mode,"start":start,"games":games,
            "totals":dict(sorted(totals.items())),
            "paired_p":{base:paired_p(totals["rescue_vs_"+base],
                                     totals["regression_vs_"+base])
                        for base in ("H196","H317","weak")},
            "witness_seeds":witnesses,
            "independent_original_physical_replay":audit==games,
            "coherent_original_deal_posterior":True,
            "untouched_holdouts_used":False}
    print("H323_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=MODES)
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",nargs="?",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.mode,a.start,a.games,a.audit)
