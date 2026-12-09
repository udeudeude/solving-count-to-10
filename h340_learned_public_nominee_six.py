"""H340: complete-game SIX using learned legal PUBLIC election in round TWO.

Unlike H333/H335 opening-only offline accuracy, H340 actually plays physical
original 30-card FIVE-round SIX games. FIRST round is H317 duplicate/cyclic;
SECOND round uses an H335-pretrained legal public-card election or private
three-copy monopoly to claim an unspent target, with a numerical resource
fallback; THIRD round reuses H323 certificate; FOURTH-round exact team
prescriptions reconstruct the ORIGINAL physical 30-card posterior under
THIS precise H340 opening, not H196/H331's incompatible reference.

The trained lookup was fixed on H333 original 20k training deals per count.
No validation opponent hand ever enters a live H340 policy decision.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from h317_six_rank_firewall import H317Opening
from h323_middle_round_codesign import H323Opening
from h331_second_round_phase_six import H331CoherentSix
from h333_public_nominee_census import TRAIN_N, TRAIN_SEEDS, TEST_SEEDS, train, public_owner
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from standard_champions import champion_standard

STARTS=(9341000000,9342000000)
GAMES=300
CAP=10000


@lru_cache(maxsize=1)
def frozen_training_table():
    """Fixed offline PREDEAL codebook; never train on evaluated deals."""
    # A source-level hard guard against even accidental training/validation
    # seed crossover, not a statistical assumption about exchangeability.
    assert TRAIN_SEEDS[6]+TRAIN_N < min(STARTS)
    assert max(TEST_SEEDS[6])+10000 < min(STARTS)
    return train(6,TRAIN_N)


@dataclass(frozen=True)
class H340Opening:
    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0<=seat<6:
            raise ValueError("SIX active seat and own hand needed")
        if not history:
            return H317Opening("duplicate_cyclic")(
                hand,target,history,seat,rng)
        intended=H323Opening("certificate")(
            hand,target,history,seat,rng)
        if len(history)!=1 or not 1<=target<=10:
            return intended
        first=history[0]
        if first[2]!=target:
            raise AssertionError("public target does not match first round")
        exposure=Counter(rank for _s,rank in first[1])[target]
        if exposure not in (0,2,3):
            raise AssertionError(("unreachable phase",exposure))
        if target not in hand:
            return intended
        if exposure==2:
            return target  # only one surviving physical copy
        if exposure==3:
            return intended  # no possible surviving copies
        # Exactly THREE target copies remain. All six seats can infer the same
        # owner from the public first row and the 20k PREDEAL lookup table.
        # A private three-copy monopoly is an alternative collision-safe cert.
        owner=public_owner(first,6,frozen_training_table(),"public_card")
        if seat==owner or hand.count(target)==3:
            return target
        if intended!=target:
            return intended
        alternative=[rank for rank in hand if rank!=target]
        if not alternative:
            raise AssertionError("post-round-one four-card hand lacks fallback")
        counts=Counter(hand)
        return min(alternative,key=lambda v:(v>=target,-counts[v],v))


@lru_cache(maxsize=200)
def h340_plan(public):
    if len(public)!=3:
        raise ValueError("third-round public cutoff required")
    return exact_public_team_plan_six(
        tuple(public),CAP,2,"best","h340_public_card","initial","portfolio")


@dataclass(frozen=True)
class H340CoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        if len(history)!=3 or len(hand)!=2:
            return H340Opening()(hand,target,history,seat,rng)
        tables,mass,stats=h340_plan(tuple(history))
        if not tables:
            return H340Opening()(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("actual original private hand absent",seat,own))
        if not 0<=stats[1]<=stats[2]<=mass:
            raise AssertionError("posterior objective failed monotonic test")
        chosen=tables[seat][own]
        if chosen not in hand:
            raise AssertionError("hypothetical table proposed absent own card")
        return chosen


def exact_p(a,b):
    n=a+b
    return min(1.,2*sum(comb(n,j) for j in range(min(a,b)+1))/2**n) if n else 1.


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("registered H340 new original six-seat development only")
    frozen_training_table()
    policies={"H196":champion_standard(6),
              "H331":H331CoherentSix(),
              "H340_weak":H340Opening(),
              "H340":H340CoherentSix()}
    counts=Counter()
    witnesses={}
    for j in range(games):
        seed=start+j
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical))==(5,)*6
        assert Counter(rank for h in physical for rank in h)==Counter(
            {v:3 for v in range(1,11)})
        traces={}
        wins={}
        for label,policy in policies.items():
            win,transcript=play(physical,policy,Random(seed+10000000),
                                trace=True,cards_per_turn=1)
            traces[label]=transcript
            wins[label]=win
            counts[label+"_wins"]+=int(win)
            if j<audit:
                assert (independent_replay(physical,transcript)>10)==win
                assert all(tuple(p for p,_ in moves)==tuple(range(6))
                           for _,moves,_ in transcript)
        assert traces["H331"][0]==traces["H340"][0]
        assert traces["H340"][:3]==traces["H340_weak"][:3]
        counts["second_round_modified"]+=int(
            traces["H340"][:2]!=traces["H331"][:2])
        if len(traces["H340"])>=2:
            public_first=traces["H340"][0]
            t=public_first[2]
            if t<=10:
                exposure=Counter(v for _p,v in public_first[1])[t]
                assert exposure in (0,2,3)
                counts["phase_"+str(exposure)]+=1
                claims=sum(v==t for _p,v in traces["H340"][1][1])
                counts["second_target_claims"]+=claims
                if exposure in (0,2):
                    assert claims<=1
                if exposure==2:
                    assert claims==1
        for name in ("H196","H331","H340_weak"):
            a=wins["H340"];b=wins[name]
            counts["rescue_vs_"+name]+=int(a and not b)
            counts["regression_vs_"+name]+=int(b and not a)
            if a and not b:witnesses.setdefault("rescue_vs_"+name,seed)
            if b and not a:witnesses.setdefault("regression_vs_"+name,seed)
        if len(traces["H340"])>3:
            prefix=traces["H340"][:3]
            tables,mass,stats=h340_plan(prefix)
            counts["eligible_plan"]+=int(bool(tables))
            counts["capped_plan"]+=int(not tables and stats[0]>CAP)
            if tables:
                assert 0<=stats[1]<=stats[2]<=mass
                counts["strict_posterior_gain"]+=int(stats[2]>stats[1])
                if j<audit:
                    residual=[list(h) for h in physical]
                    for _before,moves,_after in prefix:
                        for seat,rank in moves:residual[seat].remove(rank)
                    for seat,hand in enumerate(residual):
                        own=tuple(sorted(hand))
                        assert prior_play_compatible(
                            H340Opening(),own,prefix,seat)
                        assert own in tables[seat]
                        assert dict(traces["H340"][3][1])[seat] == tables[seat][own]
        counts["games"]+=1
        if (j+1)%50==0:
            print("H340_PROGRESS",start,j+1,counts["H196_wins"],
                  counts["H331_wins"],counts["H340_wins"],flush=True)
    result={"players":6,"start":start,"games":games,
            "full_game_physical_wins":True,
            "original_deck_policy_conditioned_posterior":True,
            "separate_20k_pretraining_not_live_validation":True,
            "independent_physical_replay":audit==games,
            "counts":dict(sorted(counts.items())),
            "paired_p":{base:exact_p(counts["rescue_vs_"+base],
                                     counts["regression_vs_"+base])
                        for base in ("H196","H331","H340_weak")},
            "witnesses":witnesses}
    print("H340_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int,choices=STARTS)
    ap.add_argument("games",nargs="?",type=int,default=GAMES)
    ap.add_argument("--audit",type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.games,a.audit)
