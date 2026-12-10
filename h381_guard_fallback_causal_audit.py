"""H381: diagnose original-H222 SIX posterior fallbacks, no new game strategy.

Offline first 3 rows are produced by LEGAL existing H222 own/public-only
policies. Any hidden-hand inspection happens ONLY after complete play.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal,play
from h134_prefix_ceiling_standard import omniscient_two_rounds,missing_rank_certificate
from h222_coherent_guard_six import H222GuardedSix,REFERENCE,SEEDS
from standard_champions import champion_standard

MODES=("obsolete_only","resource_reroute")
CAP=10000
ORIGINAL_N=250

def paired(a,b):
    assert len(a)==len(b) and a
    rescue=sum(x and not y for x,y in zip(a,b))
    lost=sum(y and not x for x,y in zip(a,b))
    n=rescue+lost
    p=1. if not n else min(1.,2*sum(
        comb(n,k) for k in range(min(rescue,lost)+1))/2**n)
    return dict(rescues=rescue,regressions=lost,
                delta_pp=100*(rescue-lost)/len(a),exact_p_two_sided=p)

def physical_remainder(hands,history):
    own=[list(h) for h in hands]
    for before,moves,after in history:
        assert tuple(seat for seat,_v in moves)==tuple(range(6))
        for seat,value in moves:
            own[seat].remove(value)
    return tuple(tuple(h) for h in own)

def classify(public,residual,mode):
    if mode not in MODES:
        raise ValueError("registered original H222 mode")
    assert len(public)==3
    target=public[-1][2]
    feasible=bool(omniscient_two_rounds(target,residual))
    if target>10:
        return dict(reason="already_won",physical_possible=True,worlds=0)
    dead=bool(missing_rank_certificate(target,public))
    tables,mass,stats=exact_public_team_plan_six(
        tuple(public),CAP,2,"best",REFERENCE[mode],"initial","portfolio")
    worlds=stats[0]
    if dead:
        assert not tables and mass==0 and worlds==0 and not feasible
        reason="extinct"
    elif not tables:
        assert mass==0 and worlds>CAP
        reason="capped"
    else:
        assert 0<worlds<=CAP and mass>0 and stats[2]>=stats[1]
        reason="eligible"
        for seat,hand in enumerate(residual):
            pair=tuple(sorted(hand))
            assert len(pair)==2 and pair in tables[seat]
            assert tables[seat][pair] in pair
    return dict(reason=reason,physical_possible=feasible,worlds=worlds)

def cohort(start,games=ORIGINAL_N,audit=ORIGINAL_N):
    if start not in SEEDS or not 2<=games<=ORIGINAL_N or not 0<=audit<=games:
        raise ValueError("H222 original historical development cohort only")
    policies={"H196":champion_standard(6)}
    policies.update({mode:H222GuardedSix(mode) for mode in MODES})
    flags={name:bytearray(games) for name in policies}
    reasons={mode:{key:bytearray(games) for key in (
        "already_won","extinct","capped","eligible","physical_possible")}
             for mode in MODES}
    tally=Counter()
    examples={}
    for i in range(games):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        assert Counter(v for h in hands for v in h)==Counter({
            v:3 for v in range(1,11)})
        histories={}
        for name,policy in policies.items():
            won,hist=play(hands,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            histories[name]=hist
            flags[name][i]=int(won)
            assert len(hist)<=5
            if not won:
                assert len(hist)==5
            if i<audit:
                assert (independent_replay(hands,hist)>10)==won
            for _before,moves,_after in hist:
                assert tuple(s for s,_v in moves)==tuple(range(6))
        for mode in MODES:
            hist=histories[mode]
            if len(hist)<3:
                # The engine permits very rare counting success before cut.
                # No two-card conditional terminal posterior was then needed.
                assert flags[mode][i] == 1
                outcome=dict(reason="already_won",physical_possible=True,worlds=0)
            else:
                public=hist[:3]
                remaining=physical_remainder(hands,public)
                assert tuple(map(len,remaining))==(2,)*6
                outcome=classify(public,remaining,mode)
            assert not flags[mode][i] or outcome["physical_possible"]
            key=outcome["reason"]
            reasons[mode][key][i]=1
            reasons[mode]["physical_possible"][i]=int(outcome["physical_possible"])
            tally[(mode,key)]+=1
            tally[(mode,"physical_possible",key)]+=int(outcome["physical_possible"])
            tally[(mode,"physically_impossible",key)]+=int(not outcome["physical_possible"])
            if key=="capped":
                tally[(mode,"cap_worlds_sum")]+=outcome["worlds"]
                tally[(mode,"cap_worlds_max")]=max(
                    tally[(mode,"cap_worlds_max")],outcome["worlds"])
            examples.setdefault((mode,key),seed)
        if (i+1)%50==0:
            print("H381_PROGRESS",start,i+1,flush=True)
    return dict(experiment="H381",start=start,count=games,
                all_original_complete_games_physically_replayed=(audit==games),
                true_wins={name:dict(wins=sum(v),flags_hex=bytes(v).hex())
                           for name,v in flags.items()},
                classification={mode:{key:dict(count=sum(vec),flags_hex=bytes(vec).hex())
                                      for key,vec in values.items()}
                                for mode,values in reasons.items()},
                paired_vs_champion={mode:paired(flags[mode],flags["H196"])
                                    for mode in MODES},
                detailed_counts={str(k):v for k,v in tally.items()},
                witnesses={str(k):v for k,v in examples.items()},
                caveat="Retrospective existing H222 development seeds; no new live strategy, no untouched holds, no three-player optimization")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,choices=SEEDS,required=True)
    p.add_argument("--games",type=int,default=ORIGINAL_N)
    p.add_argument("--audit",type=int,default=ORIGINAL_N)
    a=p.parse_args()
    print("H381_COMPLETE "+json.dumps(cohort(a.start,a.games,a.audit),
                                      sort_keys=True),flush=True)
