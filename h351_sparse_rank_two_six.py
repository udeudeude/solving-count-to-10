"""H351: sparse rank-two predeal nomination and original-deal Bayesian SIX.

H350 exact two-rank theorem: a SECOND rank2 singleton nominee improves
immediate first-round chain by only 1.65 points, but adds 16.48 points of
double rank2 expenditure on the original physical deck. H351 tests if one
rank2 nominee, with rank1 singleton and rank1/2 duplicates still authorized,
helps actual complete-team victories when the altered posterior is rebuilt.

Own-hand, public attributable plays and predeal common codebook ONLY.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from h316_protected_rank_charters import charter_action
from h317_six_rank_firewall import H317CoherentSix
from h348_single_nominee_safe_chart_six import H348CoherentSix
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

STARTS=(13951000000,13952000000)
GAMES=300
CAP=10000
CHART=((0,), (1,), (2,5), (3,0), (4,1))
assert len(CHART)==5
assert all(1<=len(v)<=2 for v in CHART)
assert all(any(seat in row for row in CHART) for seat in range(6))


def allowed_values(hand,seat):
    if not hand or not 0<=seat<6:
        raise ValueError("original six-player active private hand required")
    return tuple(v for v in sorted(set(hand))
                 if v>5 or hand.count(v)>=2 or seat in CHART[v-1])


def first_card(hand,seat):
    if len(hand)!=5 or not 0<=seat<6:
        raise ValueError("original SIX initial five-card hand required")
    c1=hand.count(1)
    if c1>=2 or (c1==1 and seat==0):
        return 1
    safe=tuple(v for v in allowed_values(hand,seat) if v!=1)
    if not safe:
        raise AssertionError(("invalid H351 covering chart",seat,hand))
    if 2 in safe:
        return 2
    original=charter_action(hand,seat,6,"duplicate_cyclic")
    if original in safe:
        return original
    anchor=2+(3*seat%9)
    return min(safe,key=lambda v:(hand.count(v)<2,(v-anchor)%9,v))


@dataclass(frozen=True)
class H351Opening:
    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<6:
            raise ValueError("private active original SIX hand required")
        if not history:
            if target!=1:
                raise AssertionError("first target must be 1")
            return first_card(hand,seat)
        if len(history)<3:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)


@lru_cache(maxsize=192)
def h351_plan(history):
    if len(history)!=3:
        raise ValueError("H351 exactly three public full rounds")
    return exact_public_team_plan_six(
        tuple(history),CAP,2,"best","h351_sparse2","initial","portfolio")


@dataclass(frozen=True)
class H351CoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        opening=H351Opening()
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,info=h351_plan(tuple(history))
        if not tables:
            return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("new H351 exact original belief excludes true own hand",seat,own))
        if not 0<=info[1]<=info[2]<=mass:
            raise AssertionError("new original-posterior objective regressions")
        action=tables[seat][own]
        if action not in hand:
            raise AssertionError("new posterior chooses absent own card")
        return action


def exact_p(a,b):
    n=a+b
    if not n:
        return 1.
    return min(1.,2*sum(comb(n,k) for k in range(min(a,b)+1))/2**n)


def cohort(start,games=GAMES,audit=GAMES):
    if (start not in STARTS or not 2<=games<=GAMES
            or not 0<=audit<=games):
        raise ValueError("H351 frozen separate original six-player development only")
    policies={
        "H196":champion_standard(6),
        "H317":H317CoherentSix("duplicate_cyclic"),
        "H348_promote2":H348CoherentSix("promote2"),
        "H351_sparse2":H351CoherentSix(),
        "H351_same_early_weak":H351Opening(),
    }
    totals=Counter()
    witnesses={}
    for index in range(games):
        seed=start+index
        original=deal(6,Random(seed))
        assert tuple(map(len,original))==(5,)*6
        assert Counter(v for h in original for v in h)==Counter(
            {v:3 for v in range(1,11)})
        traces={}
        wins={}
        for name,policy in policies.items():
            won,transcript=play(original,policy,Random(seed+10_000_000),
                                cards_per_turn=1,trace=True)
            if index<audit:
                assert (independent_replay(original,transcript)>10)==won
            assert len(transcript)<=5
            assert all(tuple(s for s,_ in actions)==tuple(range(6))
                       for _,actions,_ in transcript)
            traces[name],wins[name]=transcript,won
            totals[name+"_wins"]+=int(won)
            first=Counter(v for _,v in transcript[0][1])
            totals[name+"_rank1_unique"]+=int(first[1]==1)
            totals[name+"_rank2_unique"]+=int(first[2]==1)
            totals[name+"_chain_through_rank2"]+=int(transcript[0][2]>=3)
            totals[name+"_rank1_double"]+=int(first[1]==2)
            totals[name+"_rank2_double"]+=int(first[2]==2)
            totals[name+"_rank1_triple"]+=int(first[1]==3)
            totals[name+"_future_triple"]+=int(any(first[v]==3 for v in range(2,11)))
        assert traces["H351_sparse2"][:3]==traces["H351_same_early_weak"][:3]
        legal=Counter(v for _,v in traces["H351_sparse2"][0][1])
        assert all(legal[v]<=2 for v in range(1,6))
        assert Counter(v for _,v in traces["H351_sparse2"][0][1])[1]==Counter(
            v for _,v in traces["H348_promote2"][0][1])[1]
        totals["first_row_differs_from_H348"]+=int(
            traces["H351_sparse2"][0]!=traces["H348_promote2"][0])
        for base in ("H196","H317","H348_promote2","H351_same_early_weak"):
            prefix="H351_vs_"+base
            if wins["H351_sparse2"] and not wins[base]:
                totals[prefix+"_rescue"]+=1
                witnesses.setdefault(prefix+"_rescue_seed",seed)
            if wins[base] and not wins["H351_sparse2"]:
                totals[prefix+"_regression"]+=1
                witnesses.setdefault(prefix+"_regression_seed",seed)
        if len(traces["H351_sparse2"])>3:
            prefix=traces["H351_sparse2"][:3]
            tables,mass,info=h351_plan(tuple(prefix))
            totals["posterior_eligible"]+=int(bool(tables))
            totals["posterior_capped"]+=int(not tables and info[0]>CAP)
            if tables:
                totals["posterior_strict_improvement"]+=int(info[2]>info[1])
                if index<audit:
                    remaining=[list(h) for h in original]
                    for _before,actions,_after in prefix:
                        for seat,rank in actions:
                            remaining[seat].remove(rank)
                    for seat,hand in enumerate(remaining):
                        own=tuple(sorted(hand))
                        assert prior_play_compatible(H351Opening(),own,prefix,seat)
                        assert own in tables[seat]
                        assert dict(traces["H351_sparse2"][3][1])[seat]==tables[seat][own]
        totals["games"]+=1
        if (index+1)%50==0:
            print("H351_PROGRESS",start,index+1,
                  {n:totals[n+"_wins"] for n in policies},flush=True)
    paired={}
    for base in ("H196","H317","H348_promote2","H351_same_early_weak"):
        a=totals["H351_vs_"+base+"_rescue"]
        b=totals["H351_vs_"+base+"_regression"]
        paired[base]=dict(rescues=a,regressions=b,exact_two_sided_p=exact_p(a,b))
    result=dict(start=start,games=games,players=6,
                rules="original one card per each of 6 seats, five rounds",
                full_independent_replay=(audit==games),
                untouched_holdouts_consumed=False,
                counts=dict(sorted(totals.items())),paired=paired,
                witnesses=witnesses)
    print("H351_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=STARTS)
    parser.add_argument("games",nargs="?",type=int,default=GAMES)
    parser.add_argument("--audit",type=int,default=GAMES)
    args=parser.parse_args()
    cohort(args.start,args.games,args.audit)
