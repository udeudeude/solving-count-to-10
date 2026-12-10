"""H404 exact controlled posterior ablation on ALREADY USED H396 FIVE deals.

Exact SAME greedy planner, prior support/weight changed only by whether
counterfactual fourth-round private-certificate rule was present.
DO NOT interpret this offline selected-prefix audit as a deployable policy.
Planner reproduced from frozen H396 to enable only-prior intervention.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb,factorial,prod
from pathlib import Path
from random import Random
import argparse,json

from exact_belief import candidate_pairs,prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter
from h396_five_early_window import H396Opening,H396Five,h396_plan,MODE,CAP
from h216_five_portfolio import H216FivePortfolio
from game import deal,play

STARTS=(20403400000,20403410000)
GAMES=300
ARCHIVE=Path(__file__).with_name("H399_VERIFIED_H396_H398_ORIGINAL_RECORDS.json")

@lru_cache(maxsize=128)
def h404_plan(public, conditioned):
    """Exact physical posterior under altered H396 prior actions.

    Full public four-round attributable trace only; residual hands are five
    unknown PAIRS. Enumerate only hypothetical worlds conditional on H396's
    own opening convention, not actual opponents' private hands.
    """
    public=tuple(public)
    if len(public)!=4 or any(tuple(s for s,_v in moves)!=(0,1,2,3,4)
                             for _t,moves,_a in public):
        raise ValueError("four attributable FIVE rounds required")
    used=Counter(v for _t,moves,_a in public for _s,v in moves)
    remaining=tuple(3-used[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=10:
        raise ValueError("invalid original physical residual")
    target=public[-1][2]
    if target>10 or any(remaining[v-1]==0 for v in range(target,11)):
        return (), (0,0,0,"rank_dead_or_already_done")
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    pairs=candidate_pairs(pool)
    opened=H396Opening() if conditioned else CountCertificateCharter(5,MODE)
    prior=[Counter(v for _t,moves,_a in public for p,v in moves
                   if p==seat) for seat in range(5)]
    options=[]
    divisors=[]
    for seat in range(5):
        compatible=[]
        ds=[]
        for pair in pairs:
            if prior_play_compatible(opened,pair,public,seat):
                compatible.append(pair)
                ds.append(prod(factorial(prior[seat][v]+pair.count(v))
                               for v in range(1,11)))
        if not compatible:
            raise AssertionError(("H396 empty true-prior seat support",seat,public))
        options.append(tuple(compatible))
        divisors.append(tuple(ds))
    @lru_cache(maxsize=None)
    def count_worlds(seat,left):
        if seat==5:
            return int(not any(left))
        total=0
        for a,b in options[seat]:
            if left[a-1]<(2 if a==b else 1) or left[b-1]<1:
                continue
            next_left=list(left)
            next_left[a-1]-=1
            next_left[b-1]-=1
            total+=count_worlds(seat+1,tuple(next_left))
        return total
    nworlds=count_worlds(0,remaining)
    if nworlds==0:
        raise AssertionError("H396 actual public incompatible with all original decks")
    if nworlds>CAP:
        return (), (nworlds,0,0,"computational_fallback")

    worlds=[]
    picked=[0]*5
    denominator_unit=6**10
    def enumerate_worlds(seat,left,denom):
        if seat==5:
            if any(left):
                raise AssertionError("unallocated original cards")
            if denominator_unit%denom:
                raise AssertionError("physical multiplicity nonintegral")
            ix=tuple(picked)
            hands=tuple(options[s][ix[s]] for s in range(5))
            outcomes=0
            for mask in range(32):
                chosen=tuple(hands[s][(mask>>(4-s))&1] for s in range(5))
                counts=Counter(chosen)
                if win_from_fourth(target,
                      tuple(counts.get(v,0) for v in range(1,11)),remaining):
                    outcomes|=1<<mask
            worlds.append((ix,denominator_unit//denom,outcomes))
            return
        for j,(a,b) in enumerate(options[seat]):
            if left[a-1]<(2 if a==b else 1) or left[b-1]<1:
                continue
            next_left=list(left)
            next_left[a-1]-=1
            next_left[b-1]-=1
            picked[seat]=j
            enumerate_worlds(seat+1,tuple(next_left),
                             denom*divisors[seat][j])
    enumerate_worlds(0,remaining,1)
    if len(worlds)!=nworlds:
        raise AssertionError("posterior world enumeration mismatch")
    mass=sum(w for _idx,w,_outcome in worlds)
    assert mass>0
    def score(tables):
        return sum(w*bool(outcome&(1<<sum(tables[s][ix[s]]<<(4-s)
                          for s in range(5))))
                   for ix,w,outcome in worlds)
    def improve(tables,order):
        for _round in range(3):
            flips=0
            for seat in order:
                gains=[0]*len(options[seat])
                toggle=1<<(4-seat)
                for ix,w,outcome in worlds:
                    hand=options[seat][ix[seat]]
                    if hand[0]==hand[1]:
                        continue
                    mask=sum(tables[s][ix[s]]<<(4-s) for s in range(5))
                    gains[ix[seat]]+=w*(int(bool(outcome&(1<<(mask^toggle))))-
                                        int(bool(outcome&(1<<mask))))
                for j,g in enumerate(gains):
                    if g>0:
                        tables[seat][j]^=1
                        flips+=1
            if not flips:
                break
        return tables
    def start(kind):
        result=[]
        for seat,hands in enumerate(options):
            row=[]
            for hand in hands:
                a,b=hand
                if kind=="low": choice=0
                elif kind=="high": choice=1
                elif kind=="alternate": choice=int(seat%2==0)
                elif kind=="anti_alternate": choice=int(seat%2==1)
                elif kind=="target": choice=int(b==target and a!=target)
                elif kind=="progress": choice=int(abs(b-target)<abs(a-target))
                else: raise ValueError("unknown start")
                row.append(choice)
            result.append(row)
        return result
    best=start("low")
    best_score=score(best)
    for name in ("low","high","alternate","anti_alternate","target","progress"):
        for order in (range(5),range(4,-1,-1)):
            candidate=improve(start(name),order)
            value=score(candidate)
            if value>best_score:
                best,best_score=candidate,value
    assert 0<=best_score<=mass
    return (tuple({hand:hand[best[s][j]]
                   for j,hand in enumerate(options[s])}
                  for s in range(5)),
            (nworlds,mass,best_score,"exact_original_posterior"))


@dataclass(frozen=True)
class H404CounterfactualPlanner:
    conditioned:bool
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<4:
            return CountCertificateCharter(5,MODE)(
                hand,target,history,seat,rng)
        if len(history)!=4 or len(hand)!=2: return min(hand)
        tables,_info=h404_plan(tuple(history),self.conditioned)
        if not tables: return min(hand)
        key=tuple(sorted(hand))
        if key not in tables[seat]:
            raise AssertionError(("true hand excluded from posterior",
                                  self.conditioned,seat,key))
        return tables[seat][key]

def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("H404 retrospective source ONLY")
    doc=json.loads(ARCHIVE.read_text())
    src=next(c["source_result"] for c in doc["cohorts"] if
             c["experiment"]=="H396" and c["start"]==start)
    original_flags={
        "H216":bytes.fromhex(src["baseline"]["flags_hex"]),
        "H396":bytes.fromhex(src["candidates"]["H396_bayes"]["flags_hex"])}
    counts=Counter()
    witness={}
    for i in range(games):
        seed=start+i
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,)*5
        assert Counter(v for h in physical for v in h)==Counter({
            v:3 for v in range(1,11)})
        result={}
        trace={}
        for name,policy in (("H216",H216FivePortfolio()),
                            ("H396",H396Five("bayes"))):
            won,h=play(physical,policy,Random(seed+10000000),
                       cards_per_turn=1,trace=True)
            result[name]=bool(won)
            trace[name]=h
            assert int(won)==original_flags[name][i]
            if i<audit: assert (independent_replay(physical,h)>10)==won
        changed=trace["H216"][:4]!=trace["H396"][:4]
        counts["all"]+=1
        counts["changed_fourth"]+=int(changed)
        if changed:
            assert not result["H216"]
            continue
        counts["same_fourth"]+=1
        if len(trace["H216"])<5:
            counts["early_ended"]+=1
            continue
        public=tuple(trace["H216"][:4])
        new_tables,newinfo=h404_plan(public,True)
        fixed_tables,fixedinfo=h404_plan(public,False)
        true_tables,trueinfo=h396_plan(public)
        assert (new_tables,newinfo)==(true_tables,trueinfo),(
            "H404 changed H396 search as well as likelihood",seed)
        for name,conditioned in (("same_planner_old_prior",False),
                                  ("same_planner_new_prior",True)):
            won,h=play(physical,H404CounterfactualPlanner(conditioned),
                       Random(seed+10000000),cards_per_turn=1,trace=True)
            assert h[:4]==trace["H216"][:4]
            if i<audit:assert (independent_replay(physical,h)>10)==won
            result[name]=bool(won)
            trace[name]=h
        assert result["same_planner_new_prior"]==result["H396"]
        assert trace["same_planner_new_prior"]==trace["H396"]
        counts["eligible_same_fourth"]+=1
        if fixed_tables and new_tables:
            counts["both_exact"]+=1
        else:
            counts["any_fallback"]+=1
        if result["H396"] and not result["H216"]:
            counts["silent_rescue"]+=1
            witness.setdefault("silent_rescue",seed)
            if result["same_planner_old_prior"]:
                counts["silent_rescue_old_prior_planner_also_wins"]+=1
                witness.setdefault("silent_rescue_old_prior_planner_also_wins",seed)
            else:
                counts["silent_rescue_requires_new_prior_under_fixed_planner"]+=1
                witness.setdefault("silent_rescue_requires_new_prior_under_fixed_planner",seed)
        if result["same_planner_new_prior"] and not result["same_planner_old_prior"]:
            counts["posterior_only_planner_rescues"]+=1
            witness.setdefault("posterior_only_planner_rescues",seed)
        if result["same_planner_old_prior"] and not result["same_planner_new_prior"]:
            counts["posterior_only_planner_regressions"]+=1
            witness.setdefault("posterior_only_planner_regressions",seed)
        if result["same_planner_old_prior"] and not result["H216"]:
            counts["old_prior_same_planner_vs_H216_rescues"]+=1
        if result["H216"] and not result["same_planner_old_prior"]:
            counts["old_prior_same_planner_vs_H216_regressions"]+=1
        if (i+1)%50==0:print("H404_PROGRESS",start,i+1,flush=True)
    assert counts["silent_rescue"]==(4 if start==STARTS[0] else 3)
    output=dict(experiment="H404",start=start,games=games,players=5,
        prior_and_planner_separately_controlled=True,
        no_new_virgin_holdouts=True,original_flags_exactly_replayed=True,
        counts=dict(counts),first_witnesses=witness,
        warning="Retrospective observed SAME-prefix subset only. Control and changed planner use the same H396 search but different hypothetical prior opening. No inference of new playable overall win rate.")
    print("H404_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
